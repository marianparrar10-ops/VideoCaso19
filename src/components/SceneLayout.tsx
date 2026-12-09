import React from 'react';
import {AbsoluteFill, Img, interpolate, useCurrentFrame} from 'remotion';
import {z} from 'zod';

export const scenePropsSchema = z.object({
  image: z.string(),
  eyebrow: z.string(),
  title: z.string(),
  description: z.string(),
  accent: z.string().default('#F5A34A'),
  badge: z.string().optional(),
});
export type SceneProps = z.input<typeof scenePropsSchema>;

// Los fondos ya contienen los títulos y gráficos de cada escena.
// Este componente agrega movimiento determinista sin duplicar esos textos.
export const SceneLayout: React.FC<SceneProps> = ({image, accent = '#F5A34A'}) => {
  const frame = useCurrentFrame();
  const zoom = interpolate(frame, [0, 1100], [1.01, 1.065], {extrapolateRight: 'clamp'});
  const sweepX = interpolate(frame % 300, [0, 300], [-520, 2100]);
  const glow = 0.12 + 0.08 * Math.sin((frame / 30) * Math.PI * 2 * 0.5);
  return (
    <AbsoluteFill style={{backgroundColor: '#07131c', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${zoom})`}}>
        <Img src={image} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{pointerEvents: 'none'}}>
        <div style={{position: 'absolute', top: 0, bottom: 0, width: 260, left: sweepX, transform: 'skewX(-18deg)', background: `linear-gradient(90deg, transparent, ${accent}${Math.round(glow*255).toString(16).padStart(2,'0')}, transparent)`}} />
        <div style={{position: 'absolute', left: 32, top: 32, width: 10, height: 10, borderRadius: '50%', backgroundColor: accent, boxShadow: `0 0 28px ${accent}`, opacity: 0.7 + glow}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
