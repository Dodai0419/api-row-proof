---
name: api-row-proof
description: "Check five API catalog fields against the public-apis entry rules before submitting a row."
---

Use this tool to check five API catalog fields against the public-apis entry rules before submitting a row.

Pass a JSON array of title, description, auth, HTTPS and CORS to `python entry.py row.json`. The output is an ordered list of diagnostics for one entry. An empty array means that the entry passed. Category and table layout checks are outside this command.

Run `python demo.py` from the cloned repository for an offline example.
