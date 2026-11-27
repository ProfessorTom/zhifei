# 知非 (Zhifei)

**A community revival of [nvbn/thefuck](https://github.com/nvbn/thefuck) — where the community's fixes finally merge.**

> The name *Zhifei* (知非) comes from the ancient Chinese sage Qu Boyu: "at fifty, I knew the wrongs of my forty-nine years." To know one's errors and correct them — that is exactly what this tool does, one command at a time.

> TheFuck corrects your previous console command when you mistype it. It was one of the most beloved CLI tools ever made (98k+ stars) — and then it stopped installing: the last PyPI release shipped in **January 2022**, and current Python (3.12+) can no longer run it. Meanwhile the community kept filing fixes: **156 open pull requests**, the oldest since 2017, 24 of them in the last six months alone. This fork exists to land them.

## Why this fork

| What's stuck upstream | What we do here |
| --- | --- |
| The tool doesn't install on Python 3.12+ (`distutils`/`imp`/`pkg_resources` removed) — 19 PRs fix this same breakage | Fix first — a tool you can't install helps no one |
| Safety gaps (`rm /`, cwd escapes in `dirty_unzip`) | Land early — destructive-command safety is not optional |
| 28 real bug fixes unmerged | Absorb with full attribution |
| 39 new correction rules (apt 3.0, nushell, nix-shell, terraform, …) | One best implementation per rule, all authors credited |
| 27 near-duplicate dependency bumps | One modernized dependency set, author credited |
| 533 contributors unacknowledged | Full credit roll in [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) |

## Status

- **Triage matrix v1.0**: all 156 open PRs dispositioned — [docs/TRIAGE-MATRIX.md](docs/TRIAGE-MATRIX.md)
- **Absorption ledger**: every absorbed PR mapped to its source — [docs/ABSORPTION-LEDGER.md](docs/ABSORPTION-LEDGER.md)
- **Original README** preserved unchanged — [docs/README-upstream.md](docs/README-upstream.md)
- **MIT License preserved** (Copyright (c) 2015-2022 Vladimir Iakovlev). This fork is not affiliated with or endorsed by the upstream author.

## For contributors

If you had a PR or issue upstream: **your fixes have a place where they can actually merge.** Open an issue or PR here referencing your upstream number (e.g. `upstream #1639`) and we will prioritize it — installation breakage and safety fixes land first.

## Usage

Same as upstream — see [docs/README-upstream.md](docs/README-upstream.md) for the full manual:

```bash
➜ apt-get install vim
E: Could not open lock file /var/lib/dpkg/lock - open (13: Permission denied)

➜ fuck
sudo apt-get install vim [enter/↑/↓/ctrl+c]
```
