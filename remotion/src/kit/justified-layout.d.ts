declare module 'justified-layout' {
  type Box = {aspectRatio: number; top: number; left: number; width: number; height: number};
  type Config = {
    containerWidth?: number;
    containerPadding?: number | {top: number; right: number; bottom: number; left: number};
    boxSpacing?: number | {horizontal: number; vertical: number};
    targetRowHeight?: number;
    targetRowHeightTolerance?: number;
    maxNumRows?: number;
    forceAspectRatio?: boolean | number;
    showWidows?: boolean;
    fullWidthBreakoutRowCadence?: boolean | number;
    widowLayoutStyle?: 'left' | 'justify' | 'center';
  };
  const justifiedLayout: (input: number[], config?: Config) => {containerHeight: number; widowCount: number; boxes: Box[]};
  export default justifiedLayout;
}
