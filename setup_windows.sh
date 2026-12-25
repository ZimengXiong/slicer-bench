#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work
cd work

download() (
    name=$1
    url=https://github.com/$2/releases/download/$3/$4
    shift 4
    mkdir -p "$name"
    cd "$name"
    curl -fsSL --retry 3 "$url" -o package
    echo "$name downloaded $SECONDS"
    7z x -y package "$@" >/dev/null
    rm package
    echo "$name extracted $SECONDS"
)

mkdir -p gladius
curl -fsSL --retry 3 https://github.com/GladiusSlicer/GladiusSlicer/releases/download/v0.3.0a/gladius_slicer.exe -o gladius/gladius_slicer.exe &
pids=($!)
start() {
    download "$@" &
    pids+=($!)
}
start dev ZimengXiong/PancakeSlicer v0.6.1-dev PancakeSlicer-0.6.1-dev-win-x64.zip resources/engine
start new ZimengXiong/PancakeSlicer v0.6.0 PancakeSlicer-0.6.0-win-x64.zip resources/engine
start old ZimengXiong/PancakeSlicer v0.5.15 PancakeSlicer-0.5.15-win-x64.zip resources/engine
start orca OrcaSlicer/OrcaSlicer v2.5.4 OrcaSlicer_Windows_V2.5.4_x64_portable.zip
start prusa prusa3d/PrusaSlicer version_2.8.1 PrusaSlicer-2.8.1%2Bwin64-202409181359.zip
start super supermerill/SuperSlicer 2.5.59.13 SuperSlicer_2.5.59.13_win64_240701.zip
start bambu bambulab/BambuStudio v02.09.02.65 Bambu_Studio_v02.09.02.65-20261207204539.zip
start cura Ultimaker/Cura 5.14.1 UltiMaker-Cura-5.14.1-win64-X64.exe CuraEngine.exe '*.dll' share/cura/resources/definitions
for pid in "${pids[@]}"; do
    wait "$pid"
done
