# Changelog

## 0.2.0

bdiff can now take the place of GNU diff.

- All output formats: context (`-c`), side by side (`-y`), `ed` (`-e`, `-f`), RCS (`-n`), merged
  (`-D NAME`) and your own (`--line-format`, `--GTYPE-group-format`).
- All rules for what counts as equal: `-i`, `-b`, `-w`, `-Z`, `-E`, `-B`, `-I RE`, `--strip-trailing-cr`.
- All directory options: `-x`, `-X`, `-S`, `--from-file`, `--to-file`, `--no-dereference`,
  `--ignore-file-name-case`, `--unidirectional-new-file`.
- `-p`, `-F RE`, `-t`, `-T`, `--tabsize`, `-l`, `--palette`, the old `-NUM`, and shortened long options.
- Programs that call `diff` are tested with it: `patch`, `sdiff`, `diff3`, git, Vim, Emacs, `dpkg-source`,
  `quilt`, `colordiff`, RCS and others.
- `BDIFF_AS_DIFF=1` installs it under the name `diff` too.
- Error messages start with the name the program was called by, as GNU diff's do.
- Devices and pipes without an end no longer have to fit in memory when only their bytes count.

Install or update with:

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```

## 0.1.1

- Files made of a few repeated lines, with a large part inserted, get diffs up to four times shorter.
- Heavily changed files compare about 10% faster and take less memory.

Install or update with:

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```

## 0.1.0

The first release.

- Compares files and directory trees in GNU diff's unified and normal formats.
- `--minimal`, `--patience` and `--histogram` choose another algorithm.
- Compares directories on all cores.
- Builds for Linux on x86-64 and arm64, and for macOS on Apple silicon.

Install or update with:

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```
