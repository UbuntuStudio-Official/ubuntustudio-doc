# Live Session & Installer

The `live`, `dvd-live`, `ship-live`, and `dvd` seeds define the bootable ISO environment, input methods, installer, and offline hardware/storage support.

## Live Environment (`live` & `dvd-live`)

- **Installer**: Uses `snap:ubuntu-desktop-bootstrap/classic` (Subiquity frontend, replacing Ubiquity as of 24.04 and Calamares as of 23.10), `ubuntustudio-live-settings`, `casper`, `cryptsetup`, and `cryptsetup-initramfs`.
- **Language & Input Methods**: English language packs (`hunspell-en-us`, `wamerican`, `wbritish`) and `fcitx5` (`fcitx5-frontend-gtk3`, `fcitx5-frontend-qt6`, `fcitx5-ui-classic`, `fcitx5-table`, `fcitx5-pinyin`, `fcitx5-module-cloudpinyin`, `kde-config-fcitx5`).
- **Filesystem & Network**: `cifs-utils`, `zfsutils-linux`, and `zfs-initramfs`.

## Offline Ship-Live & Curtin (`ship-live`)

`ship-live` provides packages needed offline during or immediately after installation:

- **Network & Microcode**: `intel-microcode`, `b43-fwcutter`, `bcmwl-kernel-source`, `pptp-linux`, `sl-modem-daemon`, `libatm1`, `setserial`.
- **NVIDIA Offline Drivers (`amd64`)**: `nvidia-driver-560`, `linux-modules-nvidia-560-generic-hwe-24.04`, `linux-modules-nvidia-560-oem-24.04`, `nvidia-prime`.
- **Curtin Storage & Boot (`curtin block/deps.py` & `curthooks.py`)**: `bcache-tools`, `btrfs-progs`, `cryptsetup`, `e2fsprogs`, `jfsutils`, `lvm2`, `mdadm`, `ntfs-3g`, `open-iscsi`, `reiserfsprogs`, `xfsprogs`, `zfs-dracut`, `zfsutils-linux`, `grub-efi-amd64*`, `grub-efi-arm64*`, `grub-pc`, `shim-signed`, `efibootmgr`, `multipath-tools-boot`.
- **OEM & UEFI**: `oem-config-gtk`, `oem-config-slideshow-ubuntu`, `mokutil`, `lupin-support`.
