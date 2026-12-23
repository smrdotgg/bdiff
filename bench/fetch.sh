#!/bin/sh
# Downloads the real-world benchmark inputs to bench/corpus: two releases of SQLite and of Linux.
set -eu
cd "$(dirname "$0")"
mkdir -p corpus/linux corpus/sqlite
cd corpus

fetch() { # url, file, sha256
    [ -f "$2" ] || curl -fsSL --retry 5 -o "$2" "$1"
    echo "$3  $2" | shasum -a 256 -c - >/dev/null || { echo "$2 has the wrong checksum" >&2; exit 1; }
}

sqlite() { # year, version, sha256
    [ -d "sqlite/sqlite-amalgamation-$2" ] && return
    fetch "https://www.sqlite.org/$1/sqlite-amalgamation-$2.zip" "sqlite-$2.zip" "$3"
    unzip -q "sqlite-$2.zip" -d sqlite
    rm "sqlite-$2.zip"
}

linux() { # version, directory, sha256
    [ -d "linux/$2" ] && return
    fetch "https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-$1.tar.xz" "linux-$1.tar.xz" "$3"
    mkdir "linux/$2.part"
    tar xJf "linux-$1.tar.xz" -C "linux/$2.part" --strip-components=1
    mv "linux/$2.part" "linux/$2"
    rm "linux-$1.tar.xz"
}

sqlite 2023 3440000 93299c8d2c8397622fe00bd807204b1f58815f45bda8097bf93b3bf759a3ebad
sqlite 2025 3500000 f196539ae448ecb304f05598d8614b125ace159a63a980dca691e066250d7fa2
linux 6.6 a d926a06c63dd8ac7df3f86ee1ffc2ce2a3b81a2d168484e76b5b389aba8e56d0 &
linux 6.7 b ef31144a2576d080d8c31698e83ec9f66bf97c677fa2aaf0d5bbb9f3345b1069
wait $!
