# Changelog

## 0.3.1

Fixes a wrong diff of 0.3.0 and a crash of all releases, so please update.

- If a file of about 1 MB or more had no newline at its end and the new version had one, 0.3.0 wrote a diff
  that left an extra blank line after `patch`. Earlier releases did not.
- bdiff stopped with an error, and without a diff, for some files in which a very long line comes soon after
  many short ones.
- On one core, most large files compare 1.4 to 2 times as fast. Files with moved blocks or many
  repeated lines are faster on all cores too.
- Small files and small directories compare faster: bdiff no longer asks for the number of cores first.
- With `BLOOD_THREADS=1`, large files are mapped as a whole. Tools that show memory count these pages, which
  the system can drop, but bdiff allocates less than before.

Install or update with:

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```

## 0.3.0

Most large files compare two to three times as fast as with 0.2.0.

- Large files are compared on all cores, and no longer only directories. The output does not depend on
  how many there are, and `BLOOD_THREADS=1` keeps bdiff to one.
- Equal files are recognised without mapping them.
- Diffs of large files with moved blocks can differ from those of 0.2.0, and are often slightly shorter.
- Some large comparisons take more memory than before, up to about 55 MB in the benchmarks.
- `-E` treats a tab after a backspace or a carriage return as GNU diff does.
- A second `^` in a regular expression, as in `^^a`, stands for itself, as in GNU diff.

Install or update with:

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```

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
