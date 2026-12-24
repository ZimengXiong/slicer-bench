#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work
cd work

commit=7b32e405f0719881cca782500c822e01e3b16bf2
git init -q kit
git -C kit fetch --depth 1 https://github.com/VoronDesign/Voron-2.git "$commit"
git -C kit checkout -q --detach "$commit"

download() (
    name=$1
    repo=$2
    tag=$3
    file=$4
    mkdir -p "$name"
    cd "$name"
    echo "Downloading $file"
    curl -fsSL --retry 3 "https://github.com/$repo/releases/download/$tag/$file" -o package
    case "$file" in
        *.AppImage)
            chmod +x package
            ./package --appimage-extract >/dev/null
            ;;
        *.tar.zip) unzip -p package | tar xf - ;;
        *.tar.gz) tar xzf package ;;
    esac
    rm package
)

download new ZimengXiong/PancakeSlicer v0.6.0 PancakeSlicer-0.6.0-linux-x64.tar.gz
download old ZimengXiong/PancakeSlicer v0.5.15 PancakeSlicer-0.5.15-linux-x64.tar.gz
download orca OrcaSlicer/OrcaSlicer v2.5.4 OrcaSlicer_Linux_AppImage_Ubuntu2404_V2.5.4.AppImage
download bambu bambulab/BambuStudio v02.09.02.65 BambuStudio_ubuntu24.04-v02.09.02.65-20261208142859.AppImage
download prusa prusa3d/PrusaSlicer version_2.8.1 PrusaSlicer-2.8.1%2Blinux-x64-newer-distros-GTK3-202409181416.AppImage
download super supermerill/SuperSlicer 2.5.59.13 SuperSlicer_2.5.59.13_linux64_240701.tar.zip
download cura Ultimaker/Cura 5.14.1 UltiMaker-Cura-5.14.1-linux-X64.AppImage
