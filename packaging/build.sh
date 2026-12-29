#!/bin/bash
# Makes every package of OpenFS on Linux: packaging/build.sh <folder for the results>
#
# Needs: rustup target add x86_64-pc-windows-gnu; the packages gcc-mingw-w64-x86-64,
# nsis, dpkg, zip and libasound2-dev; and for the AppImage APPIMAGETOOL, the path of
# https://github.com/AppImage/appimagetool, with APPIMAGE_RUNTIME, that of
# https://github.com/AppImage/type2-runtime.
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)
mkdir -p "$1"
out=$(cd "$1" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
target=${CARGO_TARGET_DIR:-target}

cargo build --release --target x86_64-pc-windows-gnu
cargo build --release

# Windows: a folder to unpack, and the installer.
windows=$work/OpenFS-windows
mkdir "$windows"
cp "$target"/x86_64-pc-windows-gnu/release/{openfs,openfs-launcher}.exe "$windows"
cp README.md "$windows/README.txt"
cp -r assets "$windows"
cp -r licenses "$windows/assets"
(cd "$work" && zip -qr "$out/OpenFS-$version-windows.zip" OpenFS-windows)
makensis -V2 -DVERSION="$version" -DFILES="$windows" -DOUTPUT="$out/OpenFS-$version-setup.exe" packaging/windows/openfs.nsi

# Linux: the same tree for both.
tree=$work/tree
mkdir -p "$tree"/usr/{bin,lib/openfs,share/{applications,icons/hicolor/256x256/apps,doc/openfs}}
cp "$target"/release/{openfs,openfs-launcher} "$tree/usr/lib/openfs"
cp -r assets "$tree/usr/lib/openfs"
cp -r licenses "$tree/usr/lib/openfs/assets"
ln -s ../lib/openfs/openfs-launcher "$tree/usr/bin/openfs-launcher"
cp packaging/linux/openfs.desktop "$tree/usr/share/applications"
cp packaging/icon.png "$tree/usr/share/icons/hicolor/256x256/apps/openfs.png"
cp README.md "$tree/usr/share/doc/openfs"

deb=$work/deb
cp -a "$tree" "$deb"
mkdir "$deb/DEBIAN"
cat > "$deb/DEBIAN/control" <<END
Package: openfs
Version: $version
Section: games
Priority: optional
Architecture: amd64
Installed-Size: $(du -sk "$tree" | cut -f1)
Depends: libc6 (>= 2.39), libasound2t64 | libasound2, libwayland-client0, libxkbcommon0, libxkbcommon-x11-0, libx11-6, libxcursor1, libxi6, libvulkan1 | libegl1
Recommends: mesa-vulkan-drivers, fonts-liberation, xdg-desktop-portal
Maintainer: OpenFS <openfs@localhost>
Description: Flight simulator that can use Flight Simulator 2004 and X files
 Flies over satellite imagery, a landscape of its own, or the scenery and
 aircraft of an installed Flight Simulator 2004 or Flight Simulator X.
END
dpkg-deb --root-owner-group -Zxz --build "$deb" "$out/openfs_${version}_amd64.deb" >/dev/null

if [ -n "${APPIMAGETOOL:-}" ]; then
    app=$work/OpenFS.AppDir
    cp -a "$tree" "$app"
    ln -s usr/lib/openfs/openfs-launcher "$app/AppRun"
    cp packaging/linux/openfs.desktop packaging/icon.png "$app"
    mv "$app/icon.png" "$app/openfs.png"
    ARCH=x86_64 "$APPIMAGETOOL" --appimage-extract-and-run ${APPIMAGE_RUNTIME:+--runtime-file "$APPIMAGE_RUNTIME"} \
        --no-appstream "$app" "$out/OpenFS-$version-x86_64.AppImage" >/dev/null 2>&1
fi

mkdir "$work/OpenFS"
cp -r Cargo.toml Cargo.lock README.md crates assets tools packaging licenses third_party "$work/OpenFS"
(cd "$work" && zip -qr "$out/OpenFS-$version-source.zip" OpenFS)
