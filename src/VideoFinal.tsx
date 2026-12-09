import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile} from 'remotion';
import manifest from './data/vo-manifest.json';
import {SubtitleOverlay} from './components/SubtitleOverlay';
import {Scene1Caso} from './scenes/Scene1Caso';
import {Scene2Hechos} from './scenes/Scene2Hechos';
import {Scene3Causas} from './scenes/Scene3Causas';
import {Scene4Controles} from './scenes/Scene4Controles';
import {Scene5Cierre} from './scenes/Scene5Cierre';

const sceneComponents = [Scene1Caso, Scene2Hechos, Scene3Causas, Scene4Controles, Scene5Cierre];

export const VideoFinal: React.FC = () => {
  let from = 0;
  return (
    <AbsoluteFill style={{backgroundColor: '#07131c'}}>
      <Audio src={staticFile('audio/music/ambient-original.wav')} volume={0.16} />
      {manifest.scenes.map((scene, index) => {
        const Scene = sceneComponents[index];
        const start = from;
        from += scene.durationInFrames;
        return (
          <Sequence key={scene.id} from={start} durationInFrames={scene.durationInFrames} name={scene.id}>
            <AbsoluteFill>
              <Scene />
              <Audio src={staticFile(scene.file)} />
              <SubtitleOverlay sceneId={scene.id} />
            </AbsoluteFill>
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
