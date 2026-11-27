# Audio Production

Ubuntu Studio's audio production stack spans three seeds—`audio-core` (`ubuntustudio-audio-core`), `audio` (`ubuntustudio-audio`), and `audio-plugins` (`ubuntustudio-audio-plugins`)—organized below by functional category.

::::{grid} 1 2 2 2
:gutter: 3

:::{grid-item-card} Core, Routing & MIDI
:link: 00-core-and-routing
:link-type: doc
JACK2, PipeWire bridging, ALSA/FFADO hardware mixers, patchbays, and MIDI utilities.
:::

:::{grid-item-card} DAWs, Sequencers & Live Coding
:link: 10-daws-and-sequencers
:link-type: doc
Multi-track DAWs, session managers, loopers, and live-coding environments.
:::

:::{grid-item-card} Instruments & Synthesizers
:link: 20-instruments
:link-type: doc
Software synths, drum machines, samplers, organs, and SoundFont tools.
:::

:::{grid-item-card} FX, Reverb & Mastering
:link: 30-fx-and-reverb
:link-type: doc
Reverb, EQ, dynamics, guitar/amp modeling, pitch/time, and plugin suites.
:::

:::{grid-item-card} DJ, Broadcast & Utilities
:link: 40-dj-and-utilities
:link-type: doc
DJ mixing, internet radio, audio editors, tuners, and metering tools.
:::

::::

```{toctree}
:hidden:
:maxdepth: 2
00-core-and-routing
10-daws-and-sequencers
20-instruments
30-fx-and-reverb
40-dj-and-utilities
```
