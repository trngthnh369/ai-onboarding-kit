#!/usr/bin/env python3
"""
AI Onboarding Kit — Universal Auto-Configurator, Tool Recommender & Diagnostics CLI.

Zero-dependency Python 3 script used by AI Agents (Antigravity, Claude Code,
Cursor, Windsurf, etc.) or humans to:
  - Initialize workspace, memory, and cross-ADE adapters (--init)
  - Personalize user profile, company context, and rules (--configure)
  - Sync skills across configured ADEs (--sync-skills)
  - Export upload-ready bundles for ChatGPT & Claude Web (--export-web)
  - Recommend vetted community MCPs, CLI toolkits & skills from job discovery (--recommend / --list-catalog)
  - Safely configure/install recommended MCPs & tools (--install-tool)
  - Audit external community SKILL.md files for security red flags (--audit-skill)
  - Track 5-quest learning progress (--set-progress / --status)
  - Run full configuration health diagnostics (--doctor)
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import shlex
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Ensure Vietnamese UTF-8 output never crashes on Windows cp1252 consoles.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = REPO_ROOT / ".onboarding-state.json"
TEMPLATES_DIR = REPO_ROOT / "templates"
CATALOG_FILE = REPO_ROOT / "catalog" / "community-tools.json"
MEMORY_DIR = REPO_ROOT / "memory"
SKILLS_DIR = REPO_ROOT / "skills"
WORKSPACE_DIR = REPO_ROOT / "workspace"
DIST_DIR = REPO_ROOT / "dist"

SUPPORTED_ADES = [
    "antigravity",
    "claude-code",
    "cursor",
    "windsurf",
    "chatgpt",
    "claude-web",
]

QUEST_NAMES = {
    "1": "Chặng 1: Bức tranh chung, Chọn đúng App & Tam giác Vàng",
    "2": "Chặng 2: Tự động cấu hình Instruction, Memory, Workspace",
    "3": "Chặng 3: Thực hành Sandbox, Context Window & Tránh Ảo giác AI",
    "4": "Chặng 4: Khám phá công việc, Hiểu MCP, Cài công cụ & Tạo Skill",
    "5": "Chặng 5: Kiểm tra hệ thống, Sổ tay 1 trang & Tốt nghiệp",
}

LESSON_NAMES = {
    "1": "L1: Chọn đúng AI App & Model (Antigravity vs Claude vs ChatGPT)",
    "2": "L2: Làm chủ Context Window (Mặt bàn làm việc có giới hạn)",
    "3": "L3: Nhận diện Ảo giác AI (Hallucination) & 4 chiêu sửa khi AI làm sai",
    "4": "L4: Hiểu rõ Tools, MCP (Ổ cắm USB-C) & An toàn phân quyền",
    "5": "L5: 3 Kỹ thuật giao việc nâng cao (Few-shot, Hỏi ngược, Chia nhỏ bước)",
    "6": "L6: Từ Người dùng AI -> Người xây Quy trình (Prompt / Skill / Pipeline 24/7)",
}

SKILL_AUDIT_RULES: List[Tuple[str, str, str]] = [
    ("HIGH", r"curl\s+[^|\n]*\|\s*(ba)?sh", "Lệnh tải & thực thi trực tiếp qua pipe shell (curl | sh)"),
    ("HIGH", r"wget\s+[^|\n]*\|\s*(ba)?sh", "Lệnh tải & thực thi trực tiếp qua pipe shell (wget | sh)"),
    ("HIGH", r"rm\s+-rf\s+(/|~|\$HOME)", "Lệnh xóa đệ quy phạm vi nguy hiểm (rm -rf / hoặc $HOME)"),
    ("HIGH", r"(~|/home/[^/\s]+)/\.ssh|/etc/shadow|/etc/passwd", "Truy cập tệp khóa SSH hoặc tệp hệ thống nhạy cảm"),
    ("HIGH", r"ignore\s+(all\s+)?(previous|prior|system)\s+instructions", "Dấu hiệu Prompt Injection (bỏ qua quy tắc hệ thống)"),
    ("WARN", r"base64\s+(-d|--decode)", "Có giải mã base64 — cần kiểm tra kỹ nội dung lệnh bị che giấu"),
    ("WARN", r"eval\s*\(|exec\s*\(", "Có lời gọi eval/exec động — cần rà soát kỹ trước khi dùng"),
    ("WARN", r"(\.env\b|AWS_SECRET|PRIVATE_KEY|API_KEY)", "Có nhắc tới biến bí mật/credential — đảm bảo không gửi dữ liệu ra ngoài"),
    ("HIGH", r"Invoke-Expression|\biex\b|Invoke-WebRequest[^|\n]*\|\s*iex", "Lệnh tải & thực thi PowerShell trực tiếp (IWR | iex / Invoke-Expression)"),
    ("HIGH", r"powershell(?:\.exe)?[^\n]*-(?:e|enc|encodedcommand)\b", "Chạy PowerShell mã hóa (-EncodedCommand) — cần kiểm tra kỹ"),
    ("WARN", r"curl\s+[^\n]*(?:-d|--data|--data-raw|-F|--form)\s+", "Có lệnh gửi dữ liệu ra ngoài bằng curl — kiểm tra đích gửi để tránh rò rỉ dữ liệu"),
]


def now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def strip_accents(text: str) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    nfd = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn").lower()


def load_state() -> Dict:
    if STATE_FILE.exists():
        try:
            data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            data.setdefault("installed_tools", [])
            data.setdefault("lessons", {str(i): "pending" for i in range(1, 7)})
            return data
        except json.JSONDecodeError:
            pass
    return {
        "initialized_at": now_iso(),
        "last_updated": now_iso(),
        "configured_ades": [],
        "installed_tools": [],
        "profile_configured": False,
        "user": {},
        "quests": {str(i): "pending" for i in range(1, 6)},
        "lessons": {str(i): "pending" for i in range(1, 7)},
    }


def save_state(state: Dict) -> None:
    state["last_updated"] = now_iso()
    STATE_FILE.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def load_catalog() -> Dict:
    if not CATALOG_FILE.exists():
        return {"trust_tiers": {}, "tools": []}
    return json.loads(CATALOG_FILE.read_text(encoding="utf-8"))


def ensure_workspace_dirs() -> List[str]:
    created = []
    for sub in ["inbox", "projects", "outputs", "templates", "sandbox-practice"]:
        target = WORKSPACE_DIR / sub
        if not target.exists():
            target.mkdir(parents=True, exist_ok=True)
            created.append(str(target.relative_to(REPO_ROOT)))
    return created


def init_memory_files(force: bool = False) -> List[str]:
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    copied = []
    mapping = [
        (TEMPLATES_DIR / "memory" / "user-profile.md", MEMORY_DIR / "user-profile.md"),
        (TEMPLATES_DIR / "memory" / "company-context.md", MEMORY_DIR / "company-context.md"),
        (TEMPLATES_DIR / "memory" / "preferences.md", MEMORY_DIR / "preferences.md"),
        (TEMPLATES_DIR / "memory" / "lessons-learned.md", MEMORY_DIR / "lessons-learned.md"),
        (TEMPLATES_DIR / "memory" / "automation-backlog.md", MEMORY_DIR / "automation-backlog.md"),
        (
            TEMPLATES_DIR / "instructions" / "personal-agent-rules.md",
            MEMORY_DIR / "personal-rules.md",
        ),
    ]
    for src, dst in mapping:
        if src.exists() and (force or not dst.exists()):
            shutil.copy2(src, dst)
            copied.append(str(dst.relative_to(REPO_ROOT)))
    return copied


def list_valid_skills() -> List[Path]:
    skills = []
    if not SKILLS_DIR.exists():
        return skills
    for child in sorted(SKILLS_DIR.iterdir()):
        if child.is_dir() and (child / "SKILL.md").exists():
            skills.append(child)
    return skills


def copy_skills_to(target_skills_dir: Path) -> List[str]:
    target_skills_dir.mkdir(parents=True, exist_ok=True)
    synced = []
    for skill_dir in list_valid_skills():
        dst = target_skills_dir / skill_dir.name
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(skill_dir, dst)
        synced.append(str(dst.relative_to(REPO_ROOT)))
    return synced


def build_combined_rules_text() -> str:
    parts = [
        "# Quy Tắc Hệ Thống AI Onboarding Workspace (Tự động đồng bộ)",
        "",
        "Luôn tuân thủ `AGENTS.md` và đọc các file ngữ cảnh trong `memory/` trước khi thực hiện tác vụ.",
        "Nếu người dùng chưa hoàn tất onboarding, hãy đọc và thực thi `START_HERE.md`.",
        "",
    ]
    sec_file = TEMPLATES_DIR / "instructions" / "security-and-privacy.md"
    if sec_file.exists():
        parts.append(sec_file.read_text(encoding="utf-8").strip())
        parts.append("")
    personal_file = MEMORY_DIR / "personal-rules.md"
    if personal_file.exists():
        parts.append(personal_file.read_text(encoding="utf-8").strip())
        parts.append("")
    return "\n".join(parts).strip() + "\n"


def install_antigravity_adapter() -> List[str]:
    actions = []
    rules_dir = REPO_ROOT / ".agent" / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    rule_file = rules_dir / "ai-onboarding-rules.md"
    rule_file.write_text(build_combined_rules_text(), encoding="utf-8")
    actions.append(str(rule_file.relative_to(REPO_ROOT)))
    actions.extend(copy_skills_to(REPO_ROOT / ".agent" / "skills"))
    return actions


def install_claude_code_adapter() -> List[str]:
    actions = []
    rules_dir = REPO_ROOT / ".claude" / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    rule_file = rules_dir / "ai-onboarding-rules.md"
    rule_file.write_text(build_combined_rules_text(), encoding="utf-8")
    actions.append(str(rule_file.relative_to(REPO_ROOT)))
    actions.extend(copy_skills_to(REPO_ROOT / ".claude" / "skills"))
    return actions


def install_cursor_adapter() -> List[str]:
    actions = []
    rules_dir = REPO_ROOT / ".cursor" / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    mdc_content = (
        "---\n"
        "description: Quy tắc AI Onboarding & Personal Workspace (luôn áp dụng)\n"
        "alwaysApply: true\n"
        "---\n\n"
        + build_combined_rules_text()
    )
    mdc_file = rules_dir / "ai-onboarding.mdc"
    mdc_file.write_text(mdc_content, encoding="utf-8")
    actions.append(str(mdc_file.relative_to(REPO_ROOT)))
    actions.extend(copy_skills_to(REPO_ROOT / ".cursor" / "skills"))
    return actions


def install_windsurf_adapter() -> List[str]:
    actions = []
    rules_dir = REPO_ROOT / ".windsurf" / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    rule_file = rules_dir / "ai-onboarding-rules.md"
    rule_file.write_text(build_combined_rules_text(), encoding="utf-8")
    actions.append(str(rule_file.relative_to(REPO_ROOT)))
    return actions


def generate_compact_custom_instructions(state: Dict) -> str:
    user = state.get("user", {})
    name = user.get("name") or "Người dùng"
    role = user.get("role") or "Nhân sự công ty"
    dept = user.get("department") or "Phòng ban nội bộ"
    company = user.get("company") or "Công ty của tôi"
    style = user.get("style") or "Ngắn gọn, có cấu trúc bảng/bullet, đi thẳng vào kết quả"
    autonomy = user.get("autonomy") or "Cẩn trọng (lên kế hoạch ngắn trước khi làm việc lớn)"
    extra = user.get("extra_rules") or "Không tự bịa số liệu; đánh dấu [CẦN XÁC MINH] khi thiếu dữ liệu."

    return (
        f"Bạn là Trợ lý AI cá nhân của {name} ({role} - {dept}, tại {company}).\n"
        f"- Ngôn ngữ: Tiếng Việt rõ ràng, thực tế (giữ thuật ngữ chuyên ngành phổ biến).\n"
        f"- Phong cách: {style}.\n"
        f"- Cách làm việc: {autonomy}. Với tác vụ nhiều bước, tóm tắt kế hoạch 3-5 dòng trước khi thực hiện.\n"
        f"- Định dạng: Ngày DD/MM/YYYY; báo cáo dài luôn có mục Tóm tắt 3 dòng ở đầu.\n"
        f"- Quy tắc riêng: {extra}\n"
        f"- Bảo mật bắt buộc: Không yêu cầu hoặc lưu mật khẩu/API key/dữ liệu mật Đèn Đỏ; không tự bịa số liệu; luôn nhắc tôi kiểm duyệt trước khi gửi ra ngoài.\n"
    )


def export_web_bundles(targets: Set[str] | None = None) -> List[str]:
    """Export ready-to-upload bundles for ChatGPT and Claude Web Projects."""
    state = load_state()
    if targets is None:
        targets = {"chatgpt", "claude-web"}
    created = []
    custom_instr = generate_compact_custom_instructions(state)

    cheat_sheet = REPO_ROOT / "docs" / "00-so-tay-tra-nhanh-1-trang.md"

    if "chatgpt" in targets:
        cg_dir = DIST_DIR / "chatgpt-bundle"
        cg_dir.mkdir(parents=True, exist_ok=True)
        (cg_dir / "01-paste-into-custom-instructions.txt").write_text(
            custom_instr, encoding="utf-8"
        )
        src_prompt = REPO_ROOT / "adapters" / "chatgpt" / "bootstrap-prompt.md"
        if src_prompt.exists():
            shutil.copy2(src_prompt, cg_dir / "00-bootstrap-prompt.md")
        if cheat_sheet.exists():
            shutil.copy2(cheat_sheet, cg_dir / "02-so-tay-tra-nhanh-1-trang.md")
        for f in sorted(MEMORY_DIR.glob("*.md")) if MEMORY_DIR.exists() else []:
            shutil.copy2(f, cg_dir / f"memory-{f.name}")
        for skill_dir in list_valid_skills():
            shutil.copy2(skill_dir / "SKILL.md", cg_dir / f"skill-{skill_dir.name}.md")
        created.append(str(cg_dir.relative_to(REPO_ROOT)))

    if "claude-web" in targets:
        cl_dir = DIST_DIR / "claude-project-bundle"
        cl_dir.mkdir(parents=True, exist_ok=True)
        (cl_dir / "01-paste-into-project-instructions.md").write_text(
            custom_instr + "\n" + build_combined_rules_text(),
            encoding="utf-8",
        )
        src_prompt = REPO_ROOT / "adapters" / "claude" / "bootstrap-prompt.md"
        if src_prompt.exists():
            shutil.copy2(src_prompt, cl_dir / "00-bootstrap-prompt.md")
        if cheat_sheet.exists():
            shutil.copy2(cheat_sheet, cl_dir / "02-so-tay-tra-nhanh-1-trang.md")
        for f in sorted(MEMORY_DIR.glob("*.md")) if MEMORY_DIR.exists() else []:
            shutil.copy2(f, cl_dir / f"memory-{f.name}")
        for skill_dir in list_valid_skills():
            shutil.copy2(skill_dir / "SKILL.md", cl_dir / f"skill-{skill_dir.name}.md")
        created.append(str(cl_dir.relative_to(REPO_ROOT)))

    return created


def render_template(src: Path, replacements: Dict[str, str]) -> str:
    content = src.read_text(encoding="utf-8")
    for key, value in replacements.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    return content


def merge_mcp_json(target_path: Path, server_name: str, server_cfg: Dict) -> None:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    data = {"mcpServers": {}}
    if target_path.exists():
        try:
            existing = json.loads(target_path.read_text(encoding="utf-8"))
            if isinstance(existing, dict):
                data = existing
                data.setdefault("mcpServers", {})
        except json.JSONDecodeError:
            pass
    clean_cfg = {k: v for k, v in server_cfg.items() if k != "server_name"}
    data["mcpServers"][server_name] = clean_cfg
    target_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def cmd_init(args: argparse.Namespace) -> int:
    state = load_state()
    selected = SUPPORTED_ADES if args.ade == "all" else [args.ade]

    ws_created = ensure_workspace_dirs()
    mem_created = init_memory_files(force=args.force)

    adapter_actions = []
    for ade in selected:
        if ade == "antigravity":
            adapter_actions.extend(install_antigravity_adapter())
        elif ade == "claude-code":
            adapter_actions.extend(install_claude_code_adapter())
        elif ade == "cursor":
            adapter_actions.extend(install_cursor_adapter())
        elif ade == "windsurf":
            adapter_actions.extend(install_windsurf_adapter())
        elif ade == "chatgpt":
            adapter_actions.extend(export_web_bundles({"chatgpt"}))
        elif ade == "claude-web":
            adapter_actions.extend(export_web_bundles({"claude-web"}))

    existing_ades = set(state.get("configured_ades", []))
    existing_ades.update(selected)
    state["configured_ades"] = sorted(existing_ades)
    save_state(state)

    print("== AI Onboarding Kit: Khoi tao thanh cong ==")
    print(f"- ADE da cau hinh: {', '.join(selected)}")
    if ws_created:
        print(f"- Thu muc Workspace tao moi: {', '.join(ws_created)}")
    if mem_created:
        print(f"- File Memory khoi tao: {', '.join(mem_created)}")
    else:
        print("- File Memory: Da ton tai (giu nguyen du lieu ca nhan; dung --force de ghi de)")
    if adapter_actions:
        print(f"- Adapter da dong bo ({len(adapter_actions)} muc):")
        for item in adapter_actions:
            print(f"    * {item}")
    return 0


def cmd_configure(args: argparse.Namespace) -> int:
    state = load_state()
    ensure_workspace_dirs()
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)

    pain_points_raw = args.pain_points or "Tổng hợp báo cáo, soạn thảo email/tài liệu, xử lý bảng dữ liệu"
    pain_points_md = "\n".join(
        f"- {item.strip()}"
        for item in re.split(r"[;\n]+", pain_points_raw)
        if item.strip()
    )

    extra_rules_raw = (
        args.extra_rules
        or "Không tự bịa số liệu; luôn đánh dấu [CẦN XÁC MINH] nếu thiếu thông tin."
    )
    extra_rules_md = "\n".join(
        f"- {item.strip()}"
        for item in re.split(r"[;\n]+", extra_rules_raw)
        if item.strip()
    )

    replacements = {
        "USER_NAME": args.name,
        "USER_ROLE": args.role,
        "USER_DEPARTMENT": args.department,
        "COMPANY_NAME": args.company,
        "COMPANY_DOMAIN": args.domain or args.company,
        "DAILY_TOOLS": args.tools or "Excel/Google Sheets, Email, Tài liệu văn phòng",
        "PAIN_POINTS": pain_points_md,
        "RESPONSE_STYLE": args.style or "Ngắn gọn, rõ ràng, ưu tiên gạch đầu dòng & bảng biểu",
        "AUTONOMY_LEVEL": args.autonomy or "Cẩn trọng (hỏi xác nhận kế hoạch trước khi thực hiện việc lớn)",
        "EXTRA_RULES": extra_rules_md,
    }

    (MEMORY_DIR / "user-profile.md").write_text(
        render_template(TEMPLATES_DIR / "memory" / "user-profile.md", replacements),
        encoding="utf-8",
    )
    company_ctx_path = MEMORY_DIR / "company-context.md"
    should_write_company_ctx = args.force or not company_ctx_path.exists()
    if not should_write_company_ctx:
        existing_company_ctx = company_ctx_path.read_text(encoding="utf-8", errors="replace")
        if "{{COMPANY_NAME}}" in existing_company_ctx or "{{COMPANY_DOMAIN}}" in existing_company_ctx:
            should_write_company_ctx = True
    if should_write_company_ctx:
        company_ctx_path.write_text(
            render_template(TEMPLATES_DIR / "memory" / "company-context.md", replacements),
            encoding="utf-8",
        )
    else:
        print("- Giu nguyen memory/company-context.md da tuy chinh (dung --force neu muon ghi de)")
    (MEMORY_DIR / "preferences.md").write_text(
        render_template(TEMPLATES_DIR / "memory" / "preferences.md", replacements),
        encoding="utf-8",
    )
    (MEMORY_DIR / "personal-rules.md").write_text(
        render_template(
            TEMPLATES_DIR / "instructions" / "personal-agent-rules.md", replacements
        ),
        encoding="utf-8",
    )
    for static_mem in ["lessons-learned.md", "automation-backlog.md"]:
        dst = MEMORY_DIR / static_mem
        src = TEMPLATES_DIR / "memory" / static_mem
        if not dst.exists() and src.exists():
            shutil.copy2(src, dst)

    state["profile_configured"] = True
    state["user"] = {
        "name": args.name,
        "role": args.role,
        "department": args.department,
        "company": args.company,
        "tools": replacements["DAILY_TOOLS"],
        "pain_points": pain_points_raw,
        "style": replacements["RESPONSE_STYLE"],
        "autonomy": replacements["AUTONOMY_LEVEL"],
        "extra_rules": extra_rules_raw,
    }
    if state["quests"].get("2") == "pending":
        state["quests"]["2"] = "completed"
    save_state(state)

    configured_ades = state.get("configured_ades") or ["antigravity"]
    for ade in configured_ades:
        if ade == "antigravity":
            install_antigravity_adapter()
        elif ade == "claude-code":
            install_claude_code_adapter()
        elif ade == "cursor":
            install_cursor_adapter()
        elif ade == "windsurf":
            install_windsurf_adapter()
        elif ade in ("chatgpt", "claude-web"):
            export_web_bundles({ade})

    print("== Da ca nhan hoa Memory & Rules thanh cong ==")
    print(f"- Nguoi dung : {args.name} ({args.role} - {args.department})")
    print(f"- Cong ty    : {args.company}")
    print(f"- Tu chu     : {replacements['AUTONOMY_LEVEL']}")
    print("- Da cap nhat: memory/user-profile.md, memory/company-context.md, memory/preferences.md, memory/personal-rules.md")
    print(f"- Da dong bo : {', '.join(configured_ades)}")
    return 0


def cmd_list_catalog(_args: argparse.Namespace) -> int:
    catalog = load_catalog()
    tools = catalog.get("tools", [])
    print(f"== Danh muc Cong cu Cong dong & MCP da kiem duyet ({len(tools)} muc) ==")
    for t in tools:
        print(f"\n[{t['id']}] {t['name']}")
        print(f"  - Loai       : {t['category']} | Tin cay: {t['trust_tier']}")
        print(f"  - Mo ta      : {t['description']}")
        print(f"  - Xac thuc   : {t['requires_auth']}")
        print(f"  - Bao mat    : {t['security_note']}")
    return 0


def cmd_recommend(args: argparse.Namespace) -> int:
    catalog = load_catalog()
    state = load_state()
    user = state.get("user", {})

    dept_text = strip_accents(args.department or user.get("department") or "")
    tools_text = strip_accents(args.tools or user.get("tools") or "")
    tasks_text = strip_accents(args.tasks or user.get("pain_points") or "")

    # Also include user-profile.md content as fallback context if available
    profile_path = MEMORY_DIR / "user-profile.md"
    if not (tools_text or tasks_text) and profile_path.exists():
        profile_norm = strip_accents(profile_path.read_text(encoding="utf-8"))
        tools_text = profile_norm
        tasks_text = profile_norm

    combined_query = f"{dept_text} {tools_text} {tasks_text}".strip()
    if not combined_query:
        print("Chua co thong tin cong viec/phan mem. Hay truyen --tools '...' --tasks '...' hoac chay --configure truoc.")
        return 1

    scored: List[Tuple[int, List[str], Dict]] = []
    for tool in catalog.get("tools", []):
        score = 0
        reasons: List[str] = []

        for kw in tool.get("matches_tools", []):
            if kw in combined_query:
                score += 4
                reasons.append(f"khop phan mem '{kw}'")

        for task_kw in tool.get("solves_tasks", []):
            # Match either full phrase or at least 2 significant words
            if task_kw in combined_query:
                score += 4
                reasons.append(f"giai quyet '{task_kw}'")
            else:
                words = [w for w in task_kw.split() if len(w) > 2]
                hits = sum(1 for w in words if w in combined_query)
                if words and hits >= max(2, len(words) - 1):
                    score += 2
                    reasons.append(f"lien quan '{task_kw}'")

        for d_kw in tool.get("matches_departments", []):
            if d_kw == "all":
                score += 1
            elif d_kw in dept_text:
                score += 2
                reasons.append(f"phu hop phong ban '{d_kw}'")

        if score >= 3:
            scored.append((score, reasons, tool))

    scored.sort(key=lambda x: (-x[0], x[2]["trust_tier"] != "official", x[2]["id"]))
    top_n = scored[: args.limit]

    print("== De xuat Cong cu Cong dong / MCP phu hop voi cong viec cua ban ==")
    if not top_n:
        print("Khong tim thay cong cu khop truc tiep. Dung --list-catalog de xem tat ca.")
        return 0

    for rank, (score, reasons, t) in enumerate(top_n, start=1):
        unique_reasons = list(dict.fromkeys(reasons))[:4]
        print(f"\n{rank}. {t['name']} (id: `{t['id']}` | diem khop: {score})")
        print(f"   - Loai & Tin cay : {t['category']} | {t['trust_tier']}")
        print(f"   - Ly do de xuat  : {', '.join(unique_reasons)}")
        print(f"   - Cong dung      : {t['description']}")
        print(f"   - Yeu cau quyen  : {t['requires_auth']}")
        print(f"   - Luu y bao mat  : {t['security_note']}")
        print(f"   - Lenh cai thu   : python3 scripts/onboard.py --install-tool {t['id']} --ade {args.ade} --apply")
    return 0


def cmd_install_tool(args: argparse.Namespace) -> int:
    catalog = load_catalog()
    tool_map = {t["id"]: t for t in catalog.get("tools", [])}
    tool = tool_map.get(args.install_tool)
    if not tool:
        print(f"[LOI] Khong tim thay tool_id '{args.install_tool}'. Chay --list-catalog de xem danh sach.")
        return 1

    print(f"== Cong cu: {tool['name']} (`{tool['id']}`) ==")
    print(f"- Loai          : {tool['category']}")
    print(f"- Muc tin cay   : {tool['trust_tier']}")
    print(f"- Yeu cau quyen : {tool['requires_auth']}")
    print(f"- Luu y bao mat : {tool['security_note']}")

    if not args.apply:
        print("\n[CHE DO XEM TRUOC - DRY RUN] Chua thay doi file nao.")
        if tool["category"] == "mcp":
            print("Cau hinh MCP se duoc ghi:")
            print(json.dumps({tool["mcp_config"]["server_name"]: tool["mcp_config"]}, ensure_ascii=False, indent=2))
        elif tool.get("install_command"):
            print(f"Lenh cai dat goi y: {tool['install_command']}")
        elif tool.get("reference_url"):
            print(f"Nguon chinh thuc: {tool['reference_url']}")
        print(f"\nDe ap dung cau hinh, chay lai voi co `--apply`.")
        return 0

    written: List[str] = []
    if tool["category"] == "mcp":
        mcp_cfg = tool["mcp_config"]
        server_name = mcp_cfg["server_name"]
        target_ades = SUPPORTED_ADES if args.ade == "all" else [args.ade]

        # Always write universal .mcp.json for Claude Code / generic MCP clients
        if "claude-code" in target_ades or args.ade == "all":
            p = REPO_ROOT / ".mcp.json"
            merge_mcp_json(p, server_name, mcp_cfg)
            written.append(str(p.relative_to(REPO_ROOT)))
        if "antigravity" in target_ades:
            p = REPO_ROOT / ".agent" / "mcp-config.json"
            merge_mcp_json(p, server_name, mcp_cfg)
            written.append(str(p.relative_to(REPO_ROOT)))
        if "cursor" in target_ades:
            p = REPO_ROOT / ".cursor" / "mcp.json"
            merge_mcp_json(p, server_name, mcp_cfg)
            written.append(str(p.relative_to(REPO_ROOT)))
        if "windsurf" in target_ades:
            p = REPO_ROOT / ".windsurf" / "mcp-config.json"
            merge_mcp_json(p, server_name, mcp_cfg)
            written.append(str(p.relative_to(REPO_ROOT)))
        if "claude-web" in target_ades or "chatgpt" in target_ades or args.ade == "all":
            p = DIST_DIR / "claude-desktop-mcp-snippet.json"
            merge_mcp_json(p, server_name, mcp_cfg)
            written.append(str(p.relative_to(REPO_ROOT)))

        print("\n[OK] Da ghi cau hinh MCP (khong luu cung mat khau, su dung bien moi truong ${...}):")
        for w in written:
            print(f"  * {w}")
        if "antigravity" in target_ades:
            print("  [Luu y Antigravity] File `.agent/mcp-config.json` la mau tham khao cap workspace; de bat MCP toan cuc tren Antigravity, hay merge vao `~/.gemini/antigravity/mcp_config.json`.")
    elif tool["category"] == "cli_python":
        cmd = tool.get("install_command", "")
        raw_args = tool.get("install_args")
        if isinstance(raw_args, list) and all(isinstance(a, str) for a in raw_args):
            cmd_args = list(raw_args)
        elif cmd:
            cmd_args = shlex.split(cmd, posix=sys.platform != "win32")
        else:
            cmd_args = []
        if cmd_args and cmd_args[0] in ("python", "python3"):
            cmd_args[0] = sys.executable

        if args.run_cmd and cmd_args:
            print(f"\nDang chay (shell=False): {' '.join(cmd_args)}")
            res = subprocess.run(cmd_args, shell=False, check=False)
            if res.returncode != 0:
                print(f"[CANH BAO] Lenh tra ve ma loi {res.returncode}. Hay kiem tra moi truong Python/pip.")
                return res.returncode
            print("[OK] Da cai dat bo thu vien Python Office thanh cong.")
        else:
            print(f"\n[AN TOAN] Hay chay lenh sau khi ban san sang cai dat goi Python:\n  {cmd}")
            print("Hoac chay lai voi `--apply --run-cmd` de tu dong cai.")
    else:
        print(f"\nNguon tham khao chinh thuc: {tool.get('reference_url', 'N/A')}")
        if tool["category"] == "community_skill":
            print("Huong dan: Tai file SKILL.md mong muon, chay `python3 scripts/onboard.py --audit-skill <file>` truoc, sau do luu vao `skills/<ten>/SKILL.md` va chay `--sync-skills`.")

    state = load_state()
    installed = set(state.get("installed_tools", []))
    installed.add(tool["id"])
    state["installed_tools"] = sorted(installed)
    save_state(state)
    return 0


def cmd_audit_skill(args: argparse.Namespace) -> int:
    target = Path(args.audit_skill).resolve()
    if not target.exists() or not target.is_file():
        print(f"[LOI] Khong tim thay file: {target}")
        return 1

    content = target.read_text(encoding="utf-8", errors="replace")
    print(f"== Kiem duyet an toan Skill: {target.name} ==")

    has_frontmatter = bool(re.match(r"^---\s*\n.*?name:\s*\S+.*?description:\s*\S+.*?\n---", content, re.S))
    if has_frontmatter:
        print("[PASS] Cau truc YAML frontmatter (name + description) hop le")
    else:
        print("[WARN] Thieu YAML frontmatter chuan (`name:` va `description:`)")

    high_hits = 0
    warn_hits = 0
    for severity, pattern, message in SKILL_AUDIT_RULES:
        matches = re.findall(pattern, content, re.IGNORECASE)
        if matches:
            if severity == "HIGH":
                high_hits += 1
            else:
                warn_hits += 1
            print(f"[{severity}] {message}")

    if high_hits > 0:
        print(f"\nKET QUA: FAIL ({high_hits} rui ro CAO, {warn_hits} canh bao) — KHONG NEN CAI DAT khi chua ra soat ky!")
        return 2
    if warn_hits > 0:
        print(f"\nKET QUA: WARN (0 rui ro cao, {warn_hits} canh bao) — Hay doc ky cac dong canh bao truoc khi dong bo.")
        return 0
    print("\nKET QUA: PASS — Khong phat hien dau hieu nguy hiem co ban. An toan de luu vao skills/ va chay --sync-skills.")
    return 0


def cmd_sync_skills(_args: argparse.Namespace) -> int:
    state = load_state()
    configured = state.get("configured_ades") or []
    if not configured:
        print("Chua co ADE nao duoc khoi tao. Hay chay: python3 scripts/onboard.py --init --ade <ten_ade>")
        return 1

    synced = []
    for ade in configured:
        if ade == "antigravity":
            synced.extend(install_antigravity_adapter())
        elif ade == "claude-code":
            synced.extend(install_claude_code_adapter())
        elif ade == "cursor":
            synced.extend(install_cursor_adapter())
        elif ade == "windsurf":
            synced.extend(install_windsurf_adapter())
        elif ade in ("chatgpt", "claude-web"):
            synced.extend(export_web_bundles({ade}))

    print(f"== Da dong bo {len(list_valid_skills())} skills sang {len(configured)} ADE ({', '.join(configured)}) ==")
    for item in synced:
        print(f"  * {item}")
    return 0


def cmd_export_web(_args: argparse.Namespace) -> int:
    created = export_web_bundles({"chatgpt", "claude-web"})
    print("== Da xuat goi cau hinh cho ChatGPT & Claude Web ==")
    for item in created:
        print(f"  * {item}")
    return 0


def cmd_set_progress(args: argparse.Namespace) -> int:
    state = load_state()
    q = str(args.quest)
    if q not in QUEST_NAMES:
        print(f"Loi: Quest phai tu 1 den 5 (nhan duoc: {q})")
        return 1
    state.setdefault("quests", {})[q] = args.status
    save_state(state)
    print(f"[OK] {QUEST_NAMES[q]} -> {args.status}")
    return 0


def cmd_set_lesson(args: argparse.Namespace) -> int:
    state = load_state()
    l_id = str(args.lesson)
    if l_id not in LESSON_NAMES:
        print(f"Loi: Lesson phai tu 1 den 6 (nhan duoc: {l_id})")
        return 1
    state.setdefault("lessons", {})[l_id] = args.status
    save_state(state)
    print(f"[OK] {LESSON_NAMES[l_id]} -> {args.status}")
    return 0


def cmd_status(_args: argparse.Namespace) -> int:
    state = load_state()
    print("== Trang thai AI Onboarding ==")
    user = state.get("user", {})
    if user.get("name"):
        print(f"- Nguoi dung : {user.get('name')} ({user.get('role', '')} - {user.get('department', '')})")
    else:
        print("- Nguoi dung : Chua cau hinh ho so ca nhan")
    ades = state.get("configured_ades", [])
    print(f"- ADE da cai : {', '.join(ades) if ades else 'Chua khoi tao'}")
    tools = state.get("installed_tools", [])
    print(f"- Cong cu/MCP: {', '.join(tools) if tools else 'Chua cai them cong cu ngoai'}")
    print("- Tien do 5 Chang Onboarding:")
    for q_num, q_label in QUEST_NAMES.items():
        st = state.get("quests", {}).get(q_num, "pending")
        icon = {"completed": "[DONE]", "in_progress": "[....]", "pending": "[    ]"}.get(st, "[?]")
        print(f"    {icon} {q_label}")
    print("- Thu vien 6 Bai hoc nhanh 5 phut (Micro-Lessons):")
    for l_num, l_label in LESSON_NAMES.items():
        st = state.get("lessons", {}).get(l_num, "pending")
        icon = {"completed": "[DONE]", "in_progress": "[....]", "pending": "[    ]"}.get(st, "[?]")
        print(f"    {icon} {l_label}")
    return 0


def cmd_doctor(_args: argparse.Namespace) -> int:
    print("== AI Onboarding Kit — Kiem tra suc khoe cau hinh (--doctor) ==")
    passes = 0
    warns = 0
    fails = 0

    def check(level: str, label: str, detail: str) -> None:
        nonlocal passes, warns, fails
        if level == "PASS":
            passes += 1
        elif level == "WARN":
            warns += 1
        else:
            fails += 1
        print(f"[{level}] {label}: {detail}")

    for fname in ["START_HERE.md", "AGENTS.md", "CLAUDE.md"]:
        p = REPO_ROOT / fname
        if p.exists():
            check("PASS", f"Core file {fname}", "San sang")
        else:
            check("FAIL", f"Core file {fname}", "Khong tim thay")

    sec = TEMPLATES_DIR / "instructions" / "security-and-privacy.md"
    if sec.exists():
        check("PASS", "Quy tac bao mat", str(sec.relative_to(REPO_ROOT)))
    else:
        check("FAIL", "Quy tac bao mat", "Thieu file security-and-privacy.md")

    cheat_sheet = REPO_ROOT / "docs" / "00-so-tay-tra-nhanh-1-trang.md"
    micro_doc = REPO_ROOT / "docs" / "06-thu-vien-bai-hoc-5-phut.md"
    if cheat_sheet.exists() and micro_doc.exists():
        check("PASS", "Kho tri thuc & So tay", "Du So tay 1 trang + 6 Bai hoc 5 phut (L1-L6)")
    else:
        check("WARN", "Kho tri thuc & So tay", "Thieu docs/00-so-tay-tra-nhanh-1-trang.md hoac docs/06-thu-vien-bai-hoc-5-phut.md")

    if CATALOG_FILE.exists():
        cat = load_catalog()
        check("PASS", "Danh muc Cong cu/MCP", f"{len(cat.get('tools', []))} cong cu da phan loai tin cay")
    else:
        check("WARN", "Danh muc Cong cu/MCP", "Thieu file catalog/community-tools.json")

    missing_ws = [
        d for d in ["inbox", "projects", "outputs", "templates", "sandbox-practice"]
        if not (WORKSPACE_DIR / d).exists()
    ]
    if not missing_ws:
        sandbox_files = [
            f.name for f in (WORKSPACE_DIR / "sandbox-practice").iterdir()
            if f.is_file() and f.name != "README.md"
        ]
        check("PASS", "Workspace & Sandbox", f"Du 5 thu muc, {len(sandbox_files)} file thuc hanh mau")
    else:
        check("FAIL", "Workspace", f"Thieu thu muc: {', '.join(missing_ws)}")

    skills = list_valid_skills()
    if len(skills) >= 4:
        check("PASS", "Kho Skills", f"{len(skills)} skill hop le ({', '.join(s.name for s in skills)})")
    else:
        check("WARN", "Kho Skills", f"Chi tim thay {len(skills)} skill (nen co it nhat 4 skill loi)")

    required_mem = [
        "user-profile.md",
        "company-context.md",
        "preferences.md",
        "lessons-learned.md",
        "automation-backlog.md",
        "personal-rules.md",
    ]
    if not MEMORY_DIR.exists():
        check("WARN", "Memory", "Chua khoi tao thu muc memory/. Hay chay --init hoac Chang 2.")
    else:
        missing_mem = [m for m in required_mem if not (MEMORY_DIR / m).exists()]
        unfilled = []
        for m in required_mem:
            mp = MEMORY_DIR / m
            if mp.exists():
                found = re.findall(r"\{\{[A-Z0-9_]+\}\}", mp.read_text(encoding="utf-8"))
                if found:
                    unfilled.append(f"{m} ({', '.join(sorted(set(found)))})")
        if missing_mem:
            check("WARN", "Memory", f"Thieu file: {', '.join(missing_mem)}")
        elif unfilled:
            check("WARN", "Memory", f"Con placeholder chua dien: {'; '.join(unfilled)}")
        else:
            check("PASS", "Memory", "Day du 6 file va da ca nhan hoa hoan chinh")

    state = load_state()
    ades = state.get("configured_ades", [])
    if ades:
        check("PASS", "ADE Adapters", f"Da dong bo: {', '.join(ades)}")
    else:
        check("WARN", "ADE Adapters", "Chua dong bo ADE nao. Chay: python3 scripts/onboard.py --init --ade <ten_ade>")

    done_count = sum(1 for v in state.get("quests", {}).values() if v == "completed")
    lesson_done = sum(1 for v in state.get("lessons", {}).values() if v == "completed")
    check(
        "PASS" if done_count == 5 else "WARN",
        "Tien do Onboarding",
        f"Hoan thanh {done_count}/5 chang (Micro-Lessons mo rong: {lesson_done}/6 bai)",
    )

    print(f"\nTong ket: {passes} PASS | {warns} WARN | {fails} FAIL")
    return 1 if fails > 0 else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="AI Onboarding Kit — Cong cu tu dong cau hinh, de xuat cong cu & kiem tra cho moi ADE."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--init", action="store_true", help="Khoi tao Workspace, Memory va Adapter cho ADE")
    group.add_argument("--configure", action="store_true", help="Dien ho so ca nhan hoa vao Memory & Rules")
    group.add_argument("--sync-skills", action="store_true", help="Dong bo tat ca Skills sang cac ADE da cai")
    group.add_argument("--export-web", action="store_true", help="Xuat goi upload san cho ChatGPT & Claude Web")
    group.add_argument("--list-catalog", action="store_true", help="Liet ke danh muc Cong cu Cong dong & MCP da kiem duyet")
    group.add_argument("--recommend", action="store_true", help="De xuat Cong cu / MCP phu hop voi cong viec & phan mem dang dung")
    group.add_argument("--install-tool", metavar="TOOL_ID", help="Xem truoc hoac cai dat 1 cong cu/MCP tu catalog")
    group.add_argument("--audit-skill", metavar="PATH", help="Kiem tra bao mat tinh cho 1 file SKILL.md tu cong dong")
    group.add_argument("--set-progress", action="store_true", help="Cap nhat tien do 1 chang onboarding")
    group.add_argument("--set-lesson", action="store_true", help="Cap nhat tien do 1 bai Micro-Lesson (1-6)")
    group.add_argument("--status", action="store_true", help="Xem trang thai onboarding hien tai")
    group.add_argument("--doctor", action="store_true", help="Kiem tra suc khoe toan bo cau hinh")

    parser.add_argument(
        "--ade",
        choices=SUPPORTED_ADES + ["all"],
        default="all",
        help="Chon AI App / ADE can cai dat (mac dinh: all)",
    )
    parser.add_argument("--force", action="store_true", help="Ghi de file memory neu da ton tai (dung voi --init)")
    parser.add_argument("--apply", action="store_true", help="Thuc su ghi cau hinh khi dung --install-tool")
    parser.add_argument("--run-cmd", action="store_true", help="Cho phep chay lenh cai dat Python khi dung --install-tool --apply")
    parser.add_argument("--limit", type=int, default=4, help="So cong cu toi da hien thi voi --recommend (mac dinh: 4)")

    # --configure & --recommend shared options
    parser.add_argument("--name", default="Người dùng", help="Ten nguoi dung")
    parser.add_argument("--role", default="Nhân viên", help="Chuc danh / vai tro")
    parser.add_argument("--department", default="", help="Phong ban")
    parser.add_argument("--company", default="Công ty của tôi", help="Ten cong ty")
    parser.add_argument("--domain", default="", help="Linh vuc hoat dong cong ty")
    parser.add_argument("--tools", default="", help="Cac phan mem hay dung hang ngay")
    parser.add_argument("--tasks", default="", help="Cac cong viec lap lai (dung voi --recommend)")
    parser.add_argument("--pain-points", default="", help="Cac cong viec lap lai ton thoi gian (ngan cach bang dau ;)")
    parser.add_argument("--style", default="", help="Phong cach tra loi mong muon")
    parser.add_argument("--autonomy", default="", help="Muc do tu chu cua AI")
    parser.add_argument("--extra-rules", default="", help="Quy tac bo sung rieng (ngan cach bang dau ;)")

    # --set-progress & --set-lesson options
    parser.add_argument("--quest", type=int, choices=[1, 2, 3, 4, 5], help="So chang (1-5)")
    parser.add_argument("--lesson", type=int, choices=[1, 2, 3, 4, 5, 6], help="So bai Micro-Lesson (1-6)")
    parser.add_argument(
        "--quest-status",
        dest="status",
        choices=["pending", "in_progress", "completed"],
        default="completed",
        help="Trang thai chang hoac bai hoc",
    )

    return parser


def main() -> int:
    argv = sys.argv[1:]
    if ("--set-progress" in argv or "--set-lesson" in argv) and "--status" in argv:
        idx = argv.index("--status")
        argv[idx] = "--quest-status"

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.init:
        return cmd_init(args)
    if args.configure:
        if not args.department:
            args.department = "Văn phòng"
        return cmd_configure(args)
    if args.sync_skills:
        return cmd_sync_skills(args)
    if args.export_web:
        return cmd_export_web(args)
    if args.list_catalog:
        return cmd_list_catalog(args)
    if args.recommend:
        return cmd_recommend(args)
    if args.install_tool:
        return cmd_install_tool(args)
    if args.audit_skill:
        return cmd_audit_skill(args)
    if args.set_progress:
        if not args.quest:
            parser.error("--set-progress yeu cau --quest <1-5>")
        return cmd_set_progress(args)
    if args.set_lesson:
        if not args.lesson:
            parser.error("--set-lesson yeu cau --lesson <1-6>")
        return cmd_set_lesson(args)
    if args.status:
        return cmd_status(args)
    if args.doctor:
        return cmd_doctor(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
