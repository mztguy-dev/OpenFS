#!/bin/bash
# Makes the Android package: packaging/android.sh <result.apk> [architectures]
#
# Needs: rustup target add aarch64-linux-android armv7-linux-androideabi; Java; and
#   ANDROID_NDK    the NDK, version 27 or later
#   ANDROID_TOOLS  a folder of build-tools
#   ANDROID_JAR    the android.jar of a platform, 35 or later
#   KEYSTORE       the key that signs the package. It is made if it is missing. Android
#                  only installs an update that has the same key, so keep the file.
#   KEYSTORE_PASSWORD
set -euo pipefail
out=$(realpath -m "$1")
shift
cd "$(dirname "$0")/.."
[ $# -gt 0 ] || set -- aarch64 armv7
version=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)
IFS=. read -r major minor patch <<<"$version"
code=$((major * 10000 + minor * 100 + patch))
minimum=26
clang=$ANDROID_NDK/toolchains/llvm/prebuilt/linux-x86_64/bin
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

for architecture in "$@"; do
    case $architecture in
        aarch64) target=aarch64-linux-android tool=aarch64-linux-android folder=arm64-v8a ;;
        armv7) target=armv7-linux-androideabi tool=armv7a-linux-androideabi folder=armeabi-v7a ;;
        x86_64) target=x86_64-linux-android tool=x86_64-linux-android folder=x86_64 ;;
    esac
    small=${target//-/_}
    large=${small^^}
    export "CARGO_TARGET_${large}_LINKER=$clang/$tool$minimum-clang"
    export "CARGO_TARGET_${large}_RUSTFLAGS=-Clink-arg=-Wl,-z,max-page-size=16384"
    export "CC_$small=$clang/$tool$minimum-clang" "CXX_$small=$clang/$tool$minimum-clang++" "AR_$small=$clang/llvm-ar"
    cargo build --release --lib -p openfs-phone --target "$target"
    mkdir -p "$work/apk/lib/$folder"
    cp "${CARGO_TARGET_DIR:-target}/$target/release/libopenfs_phone.so" "$work/apk/lib/$folder"
done

cp -r assets "$work/assets"
cp -r licenses "$work/assets/licenses"
(cd "$work/assets" && find . -type f -printf '%P\n' | sort > ../files.txt)
(echo "$version" && cat "$work/files.txt") > "$work/assets/files.txt"
mkdir -p "$work/res/mipmap-xxxhdpi"
cp packaging/icon.png "$work/res/mipmap-xxxhdpi/icon.png"
sed "s/VERSION_CODE/$code/; s/VERSION_NAME/$version/; s/MINIMUM/$minimum/" packaging/android/AndroidManifest.xml > "$work/AndroidManifest.xml"
"$ANDROID_TOOLS/aapt2" compile --dir "$work/res" -o "$work/res.zip"
"$ANDROID_TOOLS/aapt2" link -I "$ANDROID_JAR" --manifest "$work/AndroidManifest.xml" -A "$work/assets" -o "$work/base.apk" "$work/res.zip"
(cd "$work/apk" && zip -qr ../base.apk lib)
"$ANDROID_TOOLS/zipalign" -P 16 -f 4 "$work/base.apk" "$work/aligned.apk"
if [ ! -f "$KEYSTORE" ]; then
    keytool -genkeypair -keystore "$KEYSTORE" -storepass "$KEYSTORE_PASSWORD" -alias openfs -keyalg RSA -keysize 4096 \
        -validity 20000 -dname "CN=OpenFS" 2>/dev/null
fi
mkdir -p "$(dirname "$out")"
"$ANDROID_TOOLS/apksigner" sign --ks "$KEYSTORE" --ks-pass "pass:$KEYSTORE_PASSWORD" --out "$out" "$work/aligned.apk"
rm -f "$out.idsig"
