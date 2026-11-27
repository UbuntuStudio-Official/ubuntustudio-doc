# Pre-seeds, Blacklists & Supported

## Pre-seeds (`pre-seeds`)

`pre-seeds` ensures early dependency resolution before workflow seeds are evaluated:

- `libfuse2t64` (AppImage support)
- `pipewire-pulse` (enforces PipeWire over PulseAudio)
- `osspd` (ensures `osspd` is preferred over `oss-compat`)

## Blacklist (`blacklist`)

Packages explicitly blocked from being pulled in by build or runtime dependencies:

| Category | Blacklisted Packages | Reason |
| :--- | :--- | :--- |
| Security / Server | `stunnel`, `apache`, `clamav` | Server / security policy exclusions |
| Wine / Stability | `lmms-vst-server` | Wine-dependent packages must be user-installed |
| Desktop Conflicts | `gnome-user-guide`, `gnome-control-center`, `gnome-session`, `unity`, `unity-control-center`, `unity-greeter` | Ubuntu Studio uses KDE Plasma, not GNOME/Unity |
| LibreOffice Themes | `libreoffice-style-human`, `libreoffice-style-tango` | Avoids `LP: #1483914` theme conflicts |
| `time_t64` Transition | `libdv4`, `libclthreads2`, `libfuse2`, `libimath-3-1-29` | Temporary transition blacklist in favor of `t64` packages |
| Crash Reporting | `apport-core-dump-handler` | Conflicts with `drkonqi` |
| CD Policy (`desktop-core` / `ship-live`) | `libavcodec*` | Per Ubuntu Technical Board resolution 2007-01-02 |

## Supported (`supported`)

`supported` is the final entry in `STRUCTURE` and inherits `supported-common`.
