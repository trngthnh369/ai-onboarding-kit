import React from "react";
import { Composition } from "remotion";
import { AIOnboardingIntro, TOTAL_DURATION_FRAMES } from "./Video";
import { DEFAULT_PROPS } from "./theme";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="AIOnboardingIntro"
        component={AIOnboardingIntro}
        durationInFrames={TOTAL_DURATION_FRAMES}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={DEFAULT_PROPS}
      />
    </>
  );
};
