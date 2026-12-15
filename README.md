# api-row-proof

[![CI](https://github.com/Dodai0419/api-row-proof/actions/workflows/ci.yml/badge.svg)](https://github.com/Dodai0419/api-row-proof/actions/workflows/ci.yml)

**Check five API catalog fields against the public-apis entry rules before submitting a row.**

![Actual offline demo output](output.svg)

Works with **Claude Code** and **Codex**. MIT licensed prototype.

## Quick start

Clone the repository and run the offline fixture with Python 3.11.

```bash
python demo.py
```

```text
[]
```

## The problem

Pass a JSON array of title, description, auth, HTTPS and CORS to `python entry.py row.json`. The output is an ordered list of diagnostics for one entry. An empty array means that the entry passed. Category and table layout checks are outside this command.

## The solution

| Task | Behavior |
|---|---|
| Run the selected operation | The implementation is contained in `entry.py`. |
| Compare results | Replay captured upstream outputs, exit codes and applicable file contents. |

## Use with Claude Code

```bash
/plugin marketplace add Dodai0419/api-row-proof
/plugin install api-row-proof@api-row-proof
```

## Use with Codex

Load the local plugin from the cloned repository using the included marketplace manifest. Alternatively copy the skill:

```bash
cp -r skills/api-row-proof ~/.codex/skills/
```

## Benchmarks

Run `python bench.py` offline. It prints physical source lines including comments and blank lines, then times five cold CLI executions including fixture setup. The reference is the pinned upstream script, which also contains any operations beyond the selected scope. The draft count covers its complete production CLI. Test and demo scaffolding are excluded for both.

| Measure | Upstream | Draft |
|---|---:|---:|
| Source lines | 277 | 39 |
| Same output as upstream | reference | 25/25 cases |
| External runtime packages for selected feature | 0 | 0 |

The measured improvement is code size. Timing depends on filesystem and process startup. Regenerate the shipped corpus with `python reference/record.py`. The JSONL contains all inputs and unmodified expected outputs.

## Inspired by

[public-apis/public-apis](https://github.com/public-apis/public-apis/blob/b1ac4b9bf2c238d90c75fd59a1967a019d92ea65/scripts/validate/format.py) provides the reference behavior at commit `b1ac4b9bf2c2`.

## Roadmap

- Replay the corpus when updating the pinned reference.

## License

MIT. The full upstream license and attribution are included.
