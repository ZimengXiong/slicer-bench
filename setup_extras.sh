#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work/logs work/home
root=$PWD
os=$(uname -s)
github=https://github.com

fetch() {
    curl -fsSL --retry 5 --retry-all-errors "$github/$1" -o package
    if [[ $1 == *-dev-* ]]; then
        grep -qx "$(shasum -a 256 package | cut -d ' ' -f 1)  ${1##*/}" "$root/dev.sha256"
        echo "$1 matches dev.sha256"
    fi
    case "$1" in
        *.AppImage)
            chmod +x package
            ./package --appimage-extract >/dev/null
            ;;
        *.dmg)
            yes | PAGER=cat hdiutil attach -nobrowse -readonly -mountpoint "$PWD/mount" package >/dev/null || [[ -d mount ]]
            find mount -maxdepth 3 -name '*.app' -prune -exec cp -R {} . \; || true
            hdiutil detach mount -force >/dev/null
            ls -d *.app
            ;;
        *.tar.zip) unzip -p package | tar xf - ;;
        *.zip) unzip -q package ;;
        *) tar xzf package ;;
    esac
    rm package
}

source_at() {
    git init -q .
    git fetch -q --depth 1 "$github/$1" "$2"
    git checkout -q --detach FETCH_HEAD
}

install() {
    mkdir -p "work/$1"
    cd "work/$1"
    case "$1-$os" in
        dev-Darwin) fetch ZimengXiong/PancakeSlicer/releases/download/v0.6.2-dev/PancakeSlicer-0.6.2-dev-mac-arm64.zip ;;
        dev-Linux) fetch ZimengXiong/PancakeSlicer/releases/download/v0.6.2-dev/PancakeSlicer-0.6.2-dev-linux-x64.tar.gz ;;
        prev-Darwin) fetch ZimengXiong/PancakeSlicer/releases/download/v0.6.1-dev/PancakeSlicer-0.6.1-dev-mac-arm64.zip ;;
        prev-Linux) fetch ZimengXiong/PancakeSlicer/releases/download/v0.6.1-dev/PancakeSlicer-0.6.1-dev-linux-x64.tar.gz ;;
        old-Darwin) fetch ZimengXiong/PancakeSlicer/releases/download/v0.5.15/PancakeSlicer-0.5.15-mac-arm64.zip ;;
        old-Linux) fetch ZimengXiong/PancakeSlicer/releases/download/v0.5.15/PancakeSlicer-0.5.15-linux-x64.tar.gz ;;
        new-Darwin) fetch ZimengXiong/PancakeSlicer/releases/download/v0.6.0/PancakeSlicer-0.6.0-mac-arm64.zip ;;
        new-Linux) fetch ZimengXiong/PancakeSlicer/releases/download/v0.6.0/PancakeSlicer-0.6.0-linux-x64.tar.gz ;;
        orca-Darwin) fetch OrcaSlicer/OrcaSlicer/releases/download/v2.5.4/OrcaSlicer_Mac_universal_V2.5.4.dmg ;;
        orca-Linux) fetch OrcaSlicer/OrcaSlicer/releases/download/v2.5.4/OrcaSlicer_Linux_AppImage_Ubuntu2404_V2.5.4.AppImage ;;
        bambu-Darwin) fetch bambulab/BambuStudio/releases/download/v02.09.02.65/Bambu_Studio_v02.09.02.65-20261207204539.dmg ;;
        bambu-Linux) fetch bambulab/BambuStudio/releases/download/v02.09.02.65/BambuStudio_ubuntu24.04-v02.09.02.65-20261208142859.AppImage ;;
        super-Darwin) fetch supermerill/SuperSlicer/releases/download/2.5.59.13/SuperSlicer_2.5.59.13_macos_arm_240701.dmg ;;
        super-Linux) fetch supermerill/SuperSlicer/releases/download/2.5.59.13/SuperSlicer_2.5.59.13_linux64_240701.tar.zip ;;
        gladius-Linux) fetch GladiusSlicer/GladiusSlicer/releases/download/v0.3.0a/gladius_slicer.tar.gz ;;
        prusa-Linux)
            sudo apt-get update -q
            sudo apt-get install -qy --no-install-recommends flatpak
            export FLATPAK_USER_DIR=$PWD/flat
            app=com.prusa3d.PrusaSlicer
            flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
            flatpak install --user -y --noninteractive --no-related flathub "$app"
            revision=1e56c9157b538e72cbe2ba68ef8207deb7a37faef3c27a1d7bb760d4ff592bfa
            [[ $(flatpak info --user --show-commit "$app") == "$revision" ]] || flatpak update --user -y --noninteractive --no-related --commit="$revision" "$app"
            files=$(readlink -f "$(flatpak info --user --show-location "$app")")/files
            libraries=$(readlink -f "$(flatpak info --user --show-location "$(flatpak info --user --show-runtime "$app")")")/files/lib
            built=$root/work/prusa-built
            mkdir -p "$built/lib"
            cp "$files/bin/prusa-slicer" "$built/"
            linker=$libraries/x86_64-linux-gnu/ld-linux-x86-64.so.2
            "$linker" --library-path "$files/lib:$libraries/x86_64-linux-gnu:$libraries" --list "$built/prusa-slicer" | awk '$2 == "=>" {print $3}' | xargs cp -Lt "$built/lib"
            cp -L "$linker" "$built/lib/"
            "$built/lib/ld-linux-x86-64.so.2" --library-path "$built/lib" "$built/prusa-slicer" --help | grep 'PrusaSlicer-2.9.8'
            rm -rf flat
            ;;
        prusa-Darwin) fetch prusa3d/PrusaSlicer/releases/download/version_2.9.8/PrusaSlicer-2.9.8.dmg ;;
        cura-Darwin) fetch Ultimaker/Cura/releases/download/5.14.1/UltiMaker-Cura-5.14.1-macos-ARM64.dmg ;;
        cura-Linux) fetch Ultimaker/Cura/releases/download/5.14.1/UltiMaker-Cura-5.14.1-linux-X64.AppImage ;;
        qidi-Darwin) fetch QIDITECH/QIDIStudio/releases/download/v2.07.02.73/QIDIStudio_v02.07.02.73_MacOS_universal.dmg ;;
        qidi-Linux) fetch QIDITECH/QIDIStudio/releases/download/v2.07.02.73/QIDIStudio_v02.07.02.73_Ubuntu24.AppImage ;;
        elegoo-Darwin) fetch elegooofficial/ElegooSlicer/releases/download/v1.5.3.5/ElegooSlicer_Mac_arm64_V1.5.3.5.dmg ;;
        elegoo-Linux) fetch elegooofficial/ElegooSlicer/releases/download/v1.5.3.5/ElegooSlicer_Linux_V1.5.3.5.AppImage ;;
        creality-Darwin) fetch CrealityOfficial/CrealityPrint/releases/download/v7.3.3/CrealityPrint-7.3.3.6461-macx-arm64-Release.dmg ;;
        creality-Linux) fetch CrealityOfficial/CrealityPrint/releases/download/v7.3.3/CrealityPrint-V7.3.3.6465-x86_64-Release.AppImage ;;
        goslice-Darwin) fetch aligator/GoSlice/releases/download/v0.5.0/goslice-macos-arm64.tar.gz ;;
        goslice-Linux) fetch aligator/GoSlice/releases/download/v0.5.0/goslice-linux-amd64.tar.gz ;;
        three-*) npm install --silent --no-audit --no-fund three-slicer@0.5.0 ;;
        macslice-Darwin)
            source_at dshills/MacSlice 618507617041b5640ca8e69f060963fac019638d
            cd Core
            xcode=$(ls -d /Applications/Xcode_26*.app 2>/dev/null | sort -V | tail -1)
            [[ -z $xcode ]] || export DEVELOPER_DIR=$xcode/Contents/Developer
            swift --version
            python3 "$root/split_crc.py" Sources/SliceIO/Zip.swift
            limits=()
            for flag in -solver-expression-time-threshold=900 -solver-memory-threshold 4000000000 -solver-scope-threshold=100000000; do
                limits+=(-Xswiftc -Xfrontend -Xswiftc "$flag")
            done
            swift build -c release --product macslice "${limits[@]}"
            cp .build/release/macslice "$root/work/macslice-built/"
            find .build/release/ -maxdepth 1 -name '*.bundle' -exec cp -R {} "$root/work/macslice-built/" \;
            ;;
        mica-*)
            source_at steenfeldt/mica-slicer ff33da43fafb00d0e13954a21538f5360d1bbecc
            rustup toolchain install stable --profile minimal -c clippy -c rustfmt
            cargo build --release --locked -p mica-cli
            cp target/release/mica "$root/work/mica-built/"
            home=$root/work/mica-built/home
            mkdir -p "$home"
            HOME=$home XDG_CONFIG_HOME=$home XDG_CACHE_HOME=$home target/release/mica profiles fetch
            ;;
    esac
}

if [[ $1 == --build ]]; then
    mkdir -p "work/$2-built"
    install "$2"
    exit
fi

if [[ $1 == --one && -d work/$2-built ]]; then
    [[ $2 != mica ]] || cp -R work/mica-built/home/. work/home/
    exit
fi

if [[ $1 == --one && ($2 == macslice || $2 == mica || $2-$os == prusa-Linux) ]]; then
    echo "$2 was not built"
    exit 1
fi

if [[ $1 == --one ]]; then
    install "$2"
    exit
fi

pids=()
for name in "$@"; do
    [[ $name != low ]] || continue
    (
        if bash "$root/setup_extras.sh" --one "$name" >"work/logs/$name" 2>&1; then
            touch "work/$name.ready"
            echo "$name ready $SECONDS"
        else
            echo "$name failed $SECONDS"
            tail -40 "work/logs/$name"
        fi
    ) &
    pids+=($!)
done
wait "${pids[@]}"
[[ ! -e work/dev.ready ]] || touch work/low.ready
