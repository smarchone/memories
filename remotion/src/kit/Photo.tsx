// Image edits: what happens inside one photo's frame. Shared by every memory's composition.
import React from 'react';
import {Img} from 'remotion';

export type Edits = {
  rotate?: number; // CSS degrees, positive = clockwise (straighten from Facts, or a deliberate tilt)
  focus?: [number, number]; // focal point in % for the crop, default centre
  grade?: string; // CSS filter, e.g. 'contrast(1.08) saturate(1.05) sepia(0.06)'
  zoom?: number; // extra zoom on top of what rotation needs (e.g. video push-in; animate it per frame)
  pan?: [number, number]; // shift in % of the frame (video pan; animate it per frame)
  origin?: [number, number]; // zoom/rotate origin in %, default = focus
};

// zoom needed so a photo rotated by deg still covers a w × h frame (no corners showing)
export const coverScale = (deg: number, w: number, h: number) => {
  const t = (Math.abs(deg) * Math.PI) / 180;
  return Math.max((w * Math.cos(t) + h * Math.sin(t)) / w, (w * Math.sin(t) + h * Math.cos(t)) / h);
};

// A clipping frame with the photo cover-fitted inside it, then edited.
export const Photo: React.FC<{src: string; w: number; h: number; x?: number; y?: number; edits?: Edits; style?: React.CSSProperties}> = ({
  src,
  w,
  h,
  x,
  y,
  edits = {},
  style,
}) => {
  const {rotate = 0, focus = [50, 50], grade, zoom = 1, pan = [0, 0], origin = focus} = edits;
  return (
    <div style={{position: x === undefined ? 'relative' : 'absolute', left: x, top: y, width: w, height: h, overflow: 'hidden', ...style}}>
      <Img
        src={src}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          objectPosition: `${focus[0]}% ${focus[1]}%`,
          transformOrigin: `${origin[0]}% ${origin[1]}%`,
          translate: `${pan[0]}% ${pan[1]}%`,
          rotate: `${rotate}deg`,
          scale: String(coverScale(rotate, w, h) * zoom),
          filter: grade,
        }}
      />
    </div>
  );
};
