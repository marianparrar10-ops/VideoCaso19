import manifest from './vo-manifest.json';

export const FPS = 30;
export const WIDTH = 1920;
export const HEIGHT = 1080;
export const SCENE_TIMELINE = manifest.scenes.map((scene, index) => ({
  ...scene,
  from: manifest.scenes.slice(0, index).reduce((sum, previous) => sum + previous.durationInFrames, 0),
  fps: FPS,
}));
export const TOTAL_FRAMES = SCENE_TIMELINE.reduce((sum, scene) => sum + scene.durationInFrames, 0);
export const TOTAL_SECONDS = TOTAL_FRAMES / FPS;
