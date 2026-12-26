set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work/logs work/home
root=$PWD
os=$(uname -s)
github=https://github.com

fetch() {
    curl -fsSL --retry 5 --retry-all-errors "$github/$1" -o package
    printf '%s  %s\n' "$(shasum -a 256 package | cut -d ' ' -f 1)" "${1##*/}" | grep -Fxf - "$root/archives.sha256"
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
        *.zip) unzip -oq package ;;
        *) tar xzf package ;;
    esac
    rm package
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
        orca-Darwin) fetch OrcaSlicer/OrcaSlicer/releases/download/v2.5.4/OrcaSlicer_Mac_universal_V2.5.4.dmg ;;
        orca-Linux) fetch OrcaSlicer/OrcaSlicer/releases/download/v2.5.4/OrcaSlicer_Linux_AppImage_Ubuntu2404_V2.5.4.AppImage ;;
        bambu-Darwin) fetch bambulab/BambuStudio/releases/download/v02.09.02.65/Bambu_Studio_v02.09.02.65-20261207204539.dmg ;;
        bambu-Linux) fetch bambulab/BambuStudio/releases/download/v02.09.02.65/BambuStudio_ubuntu24.04-v02.09.02.65-20261208142859.AppImage ;;
        super-Darwin) fetch supermerill/SuperSlicer/releases/download/2.5.59.13/SuperSlicer_2.5.59.13_macos_arm_240701.dmg ;;
        super-Linux) fetch supermerill/SuperSlicer/releases/download/2.5.59.13/SuperSlicer_2.5.59.13_linux64_240701.tar.zip ;;
        prusa-Linux)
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
    esac
}

pids=()
for name in dev prev old orca prusa bambu cura super; do
    if [[ $name == prusa && $os == Linux && -x work/prusa-built/prusa-slicer ]]; then
        continue
    fi
    (install "$name") >"work/logs/$name" 2>&1 &
    pids+=($!)
done
failed=0
for pid in "${pids[@]}"; do
    wait "$pid" || failed=1
done
if [[ $failed == 1 ]]; then
    tail -n 15 work/logs/*
    exit 1
fi
