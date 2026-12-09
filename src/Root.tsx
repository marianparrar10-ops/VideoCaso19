import React from 'react';
import {Composition} from 'remotion';
import {VideoFinal} from './VideoFinal';
import manifest from './data/vo-manifest.json';

const totalFrames = manifest.scenes.reduce((sum, scene) => sum + scene.durationInFrames, 0);

export const RemotionRoot: React.FC = () => (
  <Composition
    id="VideoFinal"
    component={VideoFinal}
    durationInFrames={totalFrames}
    fps={30}
    width={1920}
    height={1080}
  />
);
