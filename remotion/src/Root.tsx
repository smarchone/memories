import React from 'react';
import {Composition, Still} from 'remotion';
import {Poster as NepalHikingPoster, POSTER_W as NH_PW, POSTER_H as NH_PH} from '../videos/nepal-hiking/Poster';
import {Poster as RajasthanFortsPoster, POSTER_W as RF_W, POSTER_H as RF_H} from '../videos/rajasthan-forts/Poster';
import {
  Memory as NepalHiking,
  DURATION as NEPAL_HIKING,
  WIDTH as NEPAL_HIKING_W,
  HEIGHT as NEPAL_HIKING_H,
} from '../videos/nepal-hiking/Memory';

// One <Composition> per memory; id = slug. The memory skill adds entries here.
export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="nepal-hiking"
      component={NepalHiking}
      durationInFrames={NEPAL_HIKING}
      fps={30}
      width={NEPAL_HIKING_W}
      height={NEPAL_HIKING_H}
      defaultProps={{quality: 'draft' as const}}
    />
    <Still id="nepal-hiking-poster" component={NepalHikingPoster} width={NH_PW} height={NH_PH} defaultProps={{quality: 'local' as const, grid: 'uniform' as const}} />
    <Still id="rajasthan-forts-poster" component={RajasthanFortsPoster} width={RF_W} height={RF_H} defaultProps={{quality: 'local' as const, grid: 'uniform' as const}} />
  </>
);
