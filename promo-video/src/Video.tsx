import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { PromoVideoProps } from "./theme";
import {
  SCENE_AUDIO,
  SCENE_DURATIONS,
  TOTAL_DURATION_FRAMES,
  TRANSITION_FRAMES,
} from "./audioManifest";
import { Scene1Hook } from "./scenes/Scene1Hook";
import { Scene2BigPicture } from "./scenes/Scene2BigPicture";
import { Scene3MagicDemo } from "./scenes/Scene3MagicDemo";
import { Scene4Journey } from "./scenes/Scene4Journey";
import { Scene5CrossADE } from "./scenes/Scene5CrossADE";
import { Scene6Outro } from "./scenes/Scene6Outro";

export { TOTAL_DURATION_FRAMES };

const VoiceTrack: React.FC<{ file: string }> = ({ file }) => (
  <Sequence from={5}>
    <Audio src={staticFile(file)} volume={1.0} />
  </Sequence>
);

export const AIOnboardingIntro: React.FC<PromoVideoProps> = (props) => {
  const timing = linearTiming({ durationInFrames: TRANSITION_FRAMES });

  return (
    <AbsoluteFill>
      {/* Upbeat corporate-tech background music */}
      <Audio src={staticFile("audio/bgm.wav")} volume={0.28} />

      <TransitionSeries>
        <TransitionSeries.Sequence durationInFrames={SCENE_DURATIONS.hook}>
          <Scene1Hook {...props} />
          <VoiceTrack file={SCENE_AUDIO.hook} />
        </TransitionSeries.Sequence>

        <TransitionSeries.Transition presentation={fade()} timing={timing} />

        <TransitionSeries.Sequence durationInFrames={SCENE_DURATIONS.bigPicture}>
          <Scene2BigPicture />
          <VoiceTrack file={SCENE_AUDIO.bigPicture} />
        </TransitionSeries.Sequence>

        <TransitionSeries.Transition
          presentation={slide({ direction: "from-right" })}
          timing={timing}
        />

        <TransitionSeries.Sequence durationInFrames={SCENE_DURATIONS.magicDemo}>
          <Scene3MagicDemo />
          <VoiceTrack file={SCENE_AUDIO.magicDemo} />
        </TransitionSeries.Sequence>

        <TransitionSeries.Transition presentation={fade()} timing={timing} />

        <TransitionSeries.Sequence durationInFrames={SCENE_DURATIONS.journey}>
          <Scene4Journey />
          <VoiceTrack file={SCENE_AUDIO.journey} />
        </TransitionSeries.Sequence>

        <TransitionSeries.Transition
          presentation={slide({ direction: "from-right" })}
          timing={timing}
        />

        <TransitionSeries.Sequence durationInFrames={SCENE_DURATIONS.crossAde}>
          <Scene5CrossADE />
          <VoiceTrack file={SCENE_AUDIO.crossAde} />
        </TransitionSeries.Sequence>

        <TransitionSeries.Transition presentation={fade()} timing={timing} />

        <TransitionSeries.Sequence durationInFrames={SCENE_DURATIONS.outro}>
          <Scene6Outro {...props} />
          <VoiceTrack file={SCENE_AUDIO.outro} />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
