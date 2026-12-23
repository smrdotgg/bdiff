# Changelog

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
