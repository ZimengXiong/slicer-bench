#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work
cd work

if [[ ${1:-} != --slicers ]]; then
    commit=7b32e405f0719881cca782500c822e01e3b16bf2
    git init -q kit
    git -C kit fetch --depth 1 https://github.com/VoronDesign/Voron-2.git "$commit"
    git -C kit checkout -q --detach "$commit"
fi
[[ ${1:-} != --kit ]] || exit 0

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
        *.tar.bz2) tar xjf package ;;
        *.tar.gz) tar xzf package ;;
    esac
    rm package
)

if [[ ${1:-} == --extra ]]; then
    download qidi QIDITECH/QIDIStudio v2.07.02.73 QIDIStudio_v02.07.02.73_Ubuntu24.AppImage
    download elegoo elegooofficial/ElegooSlicer v1.5.3.5 ElegooSlicer_Linux_V1.5.3.5.AppImage
    download snap Snapmaker/OrcaSlicer v2.4.3 Snapmaker_Orca_Linux_ubuntu_V2.4.3_x86_64.AppImage
    download classic slic3r/Slic3r 1.3.0 slic3r-1.3.0-linux-x64.tar.bz2
    echo ';LAYER_CHANGE' > layer.txt

    mkdir -p flash any
    (
        cd flash
        curl -fsSL --retry 3 'https://flashforge-resource.oss-us-east-1.aliyuncs.com/Flash%20Studio/Flash_Studio_ubuntu24.04_V1.7.8-.zip' -o package.zip
        unzip -o package.zip
        chmod +x Flash_Studio*.AppImage
        ./Flash_Studio*.AppImage --appimage-extract >/dev/null
        rm package.zip
    )
    (
        cd any
        curl -fsSL --retry 3 'https://cdn-universe-slicer.anycubic.com/prod/pool/main/a/anycubicslicernext/AnycubicSlicerNext_linux-v2.0.0.7-20261126040754.deb' -o package.deb
        ar x package.deb
        tar xf data.tar.*
        ln -sfn usr/share/AnycubicSlicerNext/resources resources
        rm package.deb data.tar.*
    )

    export FLATPAK_USER_DIR=$PWD/flat
    flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
    app=com.prusa3d.PrusaSlicer
    flatpak install --user -y --noninteractive flathub "$app"
    revision=1e56c9157b538e72cbe2ba68ef8207deb7a37faef3c27a1d7bb760d4ff592bfa
    if [[ $(flatpak info --user --show-commit "$app") != "$revision" ]]; then
        flatpak update --user -y --commit="$revision" "$app"
    fi
    exit 0
fi

pids=()
start() {
    download "$@" &
    pids+=($!)
}

if [[ ${1:-} == --ci || ${1:-} == --slicers ]]; then
    start gladius GladiusSlicer/GladiusSlicer v0.3.0a gladius_slicer.tar.gz
fi

start new ZimengXiong/PancakeSlicer v0.6.0 PancakeSlicer-0.6.0-linux-x64.tar.gz
start old ZimengXiong/PancakeSlicer v0.5.15 PancakeSlicer-0.5.15-linux-x64.tar.gz
start orca OrcaSlicer/OrcaSlicer v2.5.4 OrcaSlicer_Linux_AppImage_Ubuntu2404_V2.5.4.AppImage
start bambu bambulab/BambuStudio v02.09.02.65 BambuStudio_ubuntu24.04-v02.09.02.65-20261208142859.AppImage
start prusa prusa3d/PrusaSlicer version_2.8.1 PrusaSlicer-2.8.1%2Blinux-x64-newer-distros-GTK3-202409181416.AppImage
start super supermerill/SuperSlicer 2.5.59.13 SuperSlicer_2.5.59.13_linux64_240701.tar.zip
start cura Ultimaker/Cura 5.14.1 UltiMaker-Cura-5.14.1-linux-X64.AppImage
for pid in "${pids[@]}"; do
    wait "$pid"
done
