#!/bin/sh
# Installs bdiff from its GitHub releases.
#
#   curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
#
# BDIFF_VERSION picks a release, such as v0.1.0 (default: the latest).
# BDIFF_DIR picks the directory to install to (default: ~/.local/bin).
# BDIFF_AS_DIFF=1 also puts it there under the name `diff`, for programs that call `diff`.
set -eu

main() {
    repo=https://github.com/smrdotgg/bdiff
    dir=${BDIFF_DIR:-$HOME/.local/bin}
    case ${BDIFF_VERSION:-latest} in
        latest) from=$repo/releases/latest/download ;;
        v*) from=$repo/releases/download/$BDIFF_VERSION ;;
        *) from=$repo/releases/download/v$BDIFF_VERSION ;;
    esac

    system=$(uname -s) machine=$(uname -m)
    # A shell under Rosetta calls an Apple chip x86_64.
    if [ "$system" = Darwin ] && [ "$(sysctl -n hw.optional.arm64 2>/dev/null)" = 1 ]; then machine=arm64; fi
    case $system-$machine in
        Linux-x86_64 | Linux-amd64)
            target=linux-x86_64
            grep -qw avx2 /proc/cpuinfo || target=linux-x86_64-baseline ;;
        Linux-aarch64 | Linux-arm64) target=linux-arm64 ;;
        Darwin-arm64) target=macos-arm64 ;;
        *) fail "there is no build for $system on $machine; see $repo#build-from-source" ;;
    esac
    archive=bdiff-$target.tar.gz
    if [ "${BDIFF_AS_DIFF:-0}" = 1 ] && [ -e "$dir/diff" ] && [ "$(readlink "$dir/diff")" != bdiff ]; then
        fail "$dir/diff exists and is another program; move it away or set BDIFF_DIR"
    fi

    temp=$(mktemp -d)
    trap 'rm -rf "$temp"' EXIT
    fetch "$from/$archive" "$temp/$archive"
    fetch "$from/SHA256SUMS" "$temp/SHA256SUMS"
    want=$(awk -v name="$archive" '$2 == name { print $1 }' "$temp/SHA256SUMS")
    if command -v sha256sum >/dev/null; then got=$(sha256sum "$temp/$archive"); else got=$(shasum -a 256 "$temp/$archive"); fi
    [ -n "$want" ] && [ "${got%% *}" = "$want" ] || fail "$archive does not match its checksum"

    tar -xzf "$temp/$archive" -C "$temp" bdiff
    version=$("$temp/bdiff" --version | tail -n 1) && [ -n "$version" ] || fail "this system cannot run the $target build, which needs glibc 2.34 or later on Linux; see $repo#build-from-source"
    mkdir -p "$dir"
    # Moving within the directory replaces a running bdiff safely.
    cp "$temp/bdiff" "$dir/.bdiff.new"
    chmod 755 "$dir/.bdiff.new"
    mv -f "$dir/.bdiff.new" "$dir/bdiff"
    echo "Installed $version to $dir/bdiff"
    if [ "${BDIFF_AS_DIFF:-0}" = 1 ]; then
        ln -sf bdiff "$dir/diff"
        echo "Linked $dir/diff to it; remove that link to undo this"
        case $(command -v diff) in
            "$dir/diff") ;;
            *) echo "Another diff comes first in your PATH: put $dir before $(dirname "$(command -v diff || echo /usr/bin/diff)")" ;;
        esac
    fi
    case :$PATH: in
        *:"$dir":*) ;;
        *) echo "Add it to your PATH: export PATH=\"$dir:\$PATH\"" ;;
    esac
}

fetch() { # url, file
    if command -v curl >/dev/null; then curl -fsSL --retry 3 -o "$2" "$1"; else wget -qO "$2" "$1"; fi || fail "could not download $1"
}

fail() {
    echo "bdiff install: $1" >&2
    exit 1
}

# The whole script has arrived once this line has.
main
