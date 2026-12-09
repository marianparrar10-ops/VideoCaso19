import React from 'react';
import {useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import captions from '../data/captions.json';

type Caption = {scene: string; text: string; startMs: number; endMs: number};
const allCaptions = captions as Caption[];

export const SubtitleOverlay: React.FC<{sceneId: string}> = ({sceneId}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const ms = frame / fps * 1000;
  const current = allCaptions.find((c) => c.scene === sceneId && ms >= c.startMs && ms < c.endMs);
  const opacity = current ? interpolate(ms, [current.startMs, current.startMs + 160, current.endMs - 100, current.endMs], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  if (!current) return null;
  return (
    <div style={{position: 'absolute', left: 180, right: 180, bottom: 45, minHeight: 76, padding: '17px 28px', display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', borderRadius: 18, background: 'rgba(3,12,18,.88)', border: '1px solid rgba(145,223,176,.45)', color: '#fff', fontFamily: 'Arial, sans-serif', fontSize: 27, fontWeight: 700, lineHeight: 1.25, opacity, textShadow: '0 2px 6px #000'}}>
      {current.text}
    </div>
  );
};
