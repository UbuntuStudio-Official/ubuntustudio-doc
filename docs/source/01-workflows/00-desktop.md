# Desktop & Core Environment

Ubuntu Studio uses **KDE Plasma 6** as its desktop environment, defined across the `desktop` and `desktop-core` seeds (`ubuntustudio-desktop` and `ubuntustudio-desktop-core`).

## Desktop Metapackages & Office Suite

The `desktop` seed builds on `desktop-core` and pulls in the primary creative metapackages (`ubuntustudio-audio`, `ubuntustudio-graphics`, `ubuntustudio-photography`, `ubuntustudio-video`) alongside desktop utilities:

- **Office (`amd64`)**: `libreoffice-writer`, `libreoffice-calc`, `libreoffice-impress`, `libreoffice-qt6`, `libreoffice-kf6`, `libreoffice-plasma`, `libreoffice-style-sifr` (`libreoffice-core-nogui` is blacklisted).
- **Utilities**: `synaptic`, `vlc`, `krecorder`, `apport`, `systemd-coredump`.

## Core Plasma & Audio Stack (`desktop-core`)

- **Branding & Themes**: `ubuntustudio-default-settings`, `orchis-kde`, `orchis-gtk-theme`, `ubuntustudio-icon-theme`, `ubuntustudio-wallpapers`, `plymouth-theme-ubuntustudio`, `grub2-themes-ubuntustudio`.
- **Audio & Frameworks**: `ubuntustudio-pipewire-config`, `plasma-pipewire-settings`, `phonon4qt6-backend-gstreamer`, `baloo6`, `kio`.
- **Plasma & KDE Apps**: `plasma-desktop`, `kwin-wayland`, `plasma-discover` (with snap backend), `dolphin`, `konsole`, `okular`, `gwenview`, `kwrite`, `kde-spectacle`, `kdeconnect`, `elisa`, `partitionmanager`, `usb-creator-kde`.
- **Supporting Tools**: `ubuntustudio-installer`, `software-properties-qt`, `ubuntu-release-upgrader-qt`, `git-cola`, `cpupower-gui`, `colord-kde`, `libfuse2t64` (AppImage support).

## Pre-seeded Snaps

- `firefox`, `thunderbird`, `freeshow`
- `gnome-46-2404`, `gtk-common-themes`, `icon-theme-breeze=latest/stable/ubuntu-26.04`, `mesa-2404`, `gtk-theme-orchis`
- `snapd-desktop-integration`, `firmware-updater=1/stable/ubuntu-27.04` (`amd64`), `prompting-client=1/stable/ubuntu-27.04`, `desktop-security-center=1/stable/ubuntu-27.04`

## Desktop Conflict Exclusions

`desktop-core` explicitly blacklists packages that conflict with Plasma, privacy defaults, or CD policies:

- `!apport-core-dump-handler` (conflicts with `drkonqi`)
- `!dunst`, `!mako-notifier` (notification daemon conflicts)
- `!qt5ct`, `!qt6ct` (conflict with `plasma-integration`)
- `!xdg-desktop-portal-gnome` (conflicts with `xdg-desktop-portal-kde`)
- `!xserver-xorg-input-wacom` (breaks X11 touch events; `libinput` handles tablets)
- `!network-manager-config-connectivity*` (excluded for privacy)
- `!libavcodec*` (excluded per Ubuntu Technical Board resolution 2007-01-02)
