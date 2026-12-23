#!/bin/sh
# Builds the release archive of one target on a machine of that kind.
#
#   tools/release.sh TARGET OUT_DIR
#
# TARGET is linux-x86_64 (needs AVX2), linux-x86_64-baseline (any x86-64), linux-arm64 or
# macos-arm64. BLOOD_CC names the C compiler, and BLOOD_DIR the unpacked Blood toolchain, whose
# notices go into the archive because parts of its standard library end up in the binary.
set -eu
cd "$(dirname "$0")/.."
target=$1
mkdir -p "$2"
out=$(cd "$2" && pwd)
cc=${BLOOD_CC:-clang}
notices=${BLOOD_DIR:-$(dirname "$(command -v blood)")}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# The compiler picks its link flags by the name of BLOOD_CC, so the wrapper is called clang too.
# glibc before 2.36 cannot load packed relative relocations, so turn them off when linking.
case $target in
    linux-*) link_flags=-Wl,-z,nopack-relative-relocs ;;
    macos-*) link_flags= ;;
    *) echo "unknown target: $target" >&2; exit 2 ;;
esac
cat > "$work/clang" <<EOF
#!/bin/sh
for a in "\$@"; do
    case \$a in -E|-c|-S|--version|-dumpmachine) exec "$cc" "\$@" ;; esac
done
exec "$cc" "\$@" $link_flags
EOF
chmod +x "$work/clang"

case $target in
    linux-x86_64) export BLOOD_CPU=x86-64-v3 ;;
    linux-*) export BLOOD_CPU=generic ;;
esac
BLOOD_CC=$work/clang BLOOD_OBJ_CACHE=0 blood --db "$work/db" build -o "$work/bdiff"
strip -x "$work/bdiff"
if [ "$(uname)" = Darwin ]; then
    codesign --force --sign - --timestamp=none "$work/bdiff"
elif readelf -d "$work/bdiff" | grep -q RELR; then
    echo "$target has packed relocations" >&2; exit 1
fi

cp LICENSE README.md "$work"
cat "$notices/LICENSE" "$notices/THIRD-PARTY-NOTICES.md" "$notices/UNICODE-LICENSE.txt" > "$work/THIRD-PARTY-NOTICES"
COPYFILE_DISABLE=1 tar -czf "$out/bdiff-$target.tar.gz" -C "$work" bdiff LICENSE README.md THIRD-PARTY-NOTICES
"$work/bdiff" --version
ls -l "$out/bdiff-$target.tar.gz"
