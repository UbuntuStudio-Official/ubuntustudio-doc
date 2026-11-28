---
hide-toc: true
---

```{include} ../../README.md
:start-after: <!-- start elevator-pitch -->
:end-before: <!-- end elevator-pitch -->
```

## Scope

This documentation explains how Ubuntu Studio is assembled and maintained. It focuses on the project’s seed structure and packaging, the software selected for its creative workflows and desktop, and the configuration of its live environment and installer. It also includes project branding standards and guidance for contributors editing this documentation.

It is not a user manual for Ubuntu Studio or for individual applications, nor is it a general guide to Ubuntu administration or troubleshooting. For those topics, consult the relevant application documentation, Ubuntu documentation, or community support resources.

::::{grid} 1 2 2 2
:gutter: 3

:::{grid-item-card} Seeding & Architecture
:link: 00-overview/00-architecture
:link-type: doc
Understand how `STRUCTURE`, platform.{{ seed_platform }}, Germinate, and Ubuntu Studio metapackages work.
:::

:::{grid-item-card} Creative Workflows
:link: 01-workflows/10-audio/index
:link-type: doc
Explore Audio, Graphics, Photography, Publishing, Fonts, Video, and KDE Plasma Desktop seeds.
:::

:::{grid-item-card} Live Media & System
:link: 02-live-and-system/00-live-and-installer
:link-type: doc
Review `live`, `dvd-live`, `ship-live`, installer snaps, `pre-seeds`, and package blacklists.
:::

:::{grid-item-card} Editing Guide
:link: zz-editing/tutorial/index
:link-type: doc
Template authoring notes and MyST/Sphinx reference from `furo-embeded`.
:::

::::

```{toctree}
:caption: Overview & Standards
:hidden:
:maxdepth: 2
00-overview/00-architecture
00-overview/10-branding
```

```{toctree}
:caption: Creative Workflows
:hidden:
:maxdepth: 2
01-workflows/00-desktop
01-workflows/10-audio/index
01-workflows/20-graphics
01-workflows/30-photography
01-workflows/40-publishing
01-workflows/50-video
```

```{toctree}
:caption: Live Media & System
:hidden:
:maxdepth: 2
02-live-and-system/00-live-and-installer
02-live-and-system/10-blacklist-and-preseeds
```

```{toctree}
:caption: About
:hidden:
:maxdepth: 2
zz-editing/tutorial/index
zz-editing/formatting/index
zz-editing/theme/index
zz-editing/extensions/index
```
