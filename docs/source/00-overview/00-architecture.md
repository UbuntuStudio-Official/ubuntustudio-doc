# Seeding Architecture

Ubuntu Studio defines its default package selection, metapackages, snaps, and ISO image contents through **seeds** managed in the [`ubuntustudio` Ubuntu Seeds repository](https://git.launchpad.net/~ubuntustudio-dev/ubuntu-seeds/+git/ubuntustudio) (currently on the `tenacious` branch). As described in the [Ubuntu Seed Management documentation](https://ubuntu.com/project/docs/contributors/advanced/seed-management/) and [Ubuntu Seeds overview](https://ubuntu.com/project/docs/how-ubuntu-is-made/concepts/seeds/), Germinate parses these plain-text seed files to resolve dependencies and generate metapackages and image manifests.

## Seed Hierarchy (`STRUCTURE`)

The `STRUCTURE` file declares how Ubuntu Studio seeds inherit from `platform.tenacious` and from each other:

| Seed | Inherits From | Purpose |
| :--- | :--- | :--- |
| `desktop` | `desktop-common`, `pre-seeds` | Top-level desktop seed pulling `ubuntustudio-desktop-core`, `ubuntustudio-desktop`, and workflow metapackages |
| `desktop-core` | `desktop-common`, `pre-seeds` | KDE Plasma 6 environment, PipeWire audio configuration, themes, and core snaps |
| `pre-seeds` | `desktop-common` | Early dependency resolution (`libfuse2t64`, `pipewire-pulse`, `osspd`) |
| `audio-core` | `pre-seeds`, `desktop` | Low-latency audio utilities, JACK2, ALSA tools, FFADO, and MIDI routing |
| `audio` | `pre-seeds`, `desktop` | Digital audio workstations, synthesizers, and `ubuntustudio-audio-plugins` |
| `audio-plugins` | `pre-seeds` | LV2, LADSPA, DSSI, and SuperCollider plugin suites |
| `graphics` | `pre-seeds`, `desktop` | 2D/3D illustration, vector, raster, and animation tools |
| `photography` | `pre-seeds`, `desktop` | RAW processing, color calibration, tethering, and photo management |
| `publishing` | `pre-seeds`, `desktop`, `fonts` | Desktop publishing, font creation, OCR, and PDF tools (not on default ISO since 2021-10-30) |
| `fonts` | `desktop-common` | Curated typography collection (`ubuntustudio-fonts`; not on default ISO since 2021-11-06) |
| `video` | `pre-seeds`, `desktop` | Non-linear video editing, streaming, compositing, and stage lighting |
| `dvd-live` / `live` | `desktop`, `audio*`, `graphics`, `photography`, `video`, `live-common` | Live session environment, `fcitx5` input methods, and installer snap |
| `ship-live` | `desktop` | Offline hardware drivers, `curtin` storage/boot tools, and `oem-config` |
| `dvd` | `boot`, `dvd-live`, `ship-live` | Full bootable DVD image manifest |
| `supported` | `supported-common` | Final entry in `STRUCTURE` |

## Seed Syntax Conventions

- `* package` — Hard dependency (required in the seed / metapackage).
- `* (package)` — Recommended / optional dependency (parentheses allow removal without breaking the metapackage).
- `* !package` — Blacklisted package (explicitly excluded from resolution).
- `* snap:name` — Snap package pre-seeded into the image.
- `# comment` — Inline rationale, Launchpad bug references (`LP: #...`), or deprecation notes.
