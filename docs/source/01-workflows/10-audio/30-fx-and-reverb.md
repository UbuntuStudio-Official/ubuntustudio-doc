# FX, Reverb & Mastering

Audio effects, reverbs, equalizers, dynamics processors, guitar modeling, and multi-effect plugin suites from `audio` and `audio-plugins`.

## Reverb & Convolution

- `dragonfly-reverb-lv2` — Concert hall, room, plate, and early reflection LV2 reverbs
- `zita-rev1` — Studio-quality feedback-delay-network reverb
- `rev-plugins` — LADSPA stereo reverb plugins
- `jconvolver` — Partitioned convolution engine for impulse responses

## EQ, Filters & Dynamics

- `eq10q` — Parametric equalizer LV2 plugin suite
- `abgate` — Noise gate LV2 plugin
- `fil-plugins` — Four-band parametric EQ LADSPA plugin
- `zita-mu1` — Studio monitoring controller
- `zita-lrx` — 4-band Linkwitz-Riley crossover filter

## Guitar, Amp Modeling & Multi-FX

- `guitarix` — Virtual guitar amplifier and FX rack
- `rakarrack` — Multi-effects processor for guitar

## Pitch, Time & Modulation

- `autotalent` — Real-time pitch correction LADSPA plugin
- `zita-at1` — JACK autotuner
- `rubberband-lv2` — Time-stretching and pitch-shifting LV2 plugin
- `zita-resampler` — High-quality sample-rate conversion
- `lv2vocoder` — LV2 vocoder effect
- `wah-plugins` — Auto-wah LADSPA plugin

## Beat Slicers, Sequencers & Loop FX

- `bchoppr` — Audio stream chopping LV2 plugin
- `bsequencer` — Multi-step pattern sequencer LV2 plugin
- `bslizr` — Sequenced audio slicing LV2 plugin
- `loopino` — Loop-based audio plugin

## Comprehensive Plugin Suites

- `lsp-plugins-lv2` — Linux Studio Plugins (EQ, compressors, limiters, analyzers, delays)
- `x42-plugins` — Professional LV2 plugins (meters, dynamic EQ, mixers, filters)
- `zam-plugins` — LV2/LADSPA mastering and dynamics suite
- `dpf-plugins-lv2` — DISTRHO Plugin Framework LV2 collection
- `swh-lv2` — Steve Harris LADSPA plugins ported to LV2
- `tap-plugins`, `caps`, `cmt`, `mcp-plugins`, `csladspa` — Classic LADSPA and Csound-based effect collections

```{note}
`calf-plugins` is commented out in `audio-plugins` due to stability issues in Ardour, and `calf-ladspa` is blacklisted in `audio`.
```
