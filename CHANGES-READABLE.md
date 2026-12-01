# Readable revision record

## Revision

- Added a plain-language Overview describing the question, result, scope and open linear-in-phonon-energy ceiling.
- Added a Results at a glance table preserving theorem conditions, boundary assumptions and status labels.
- Kept the clustering theorem in the main text. Appendices A through E now hold the path representation and Wick estimates, exact tail replacement, connected expansion, canonical transfer, and method scope; Appendices F through H give the forest count, pressure-comparison obstruction, and atomic cutoff proof. Formal statements are unchanged. Proof prose received punctuation and cross-reference edits; the original mathematical branch estimate is retained.
- `paper/figures/history-split` is a schematic of the exact path-restoration proof in Appendices A and B of `paper/main.tex`. It shows both acceptance cutoffs for bond SSH and plots no data.
- Added `paper/figures/threshold-bound` from the exact threshold formula in Equation (2) of `paper/main.tex`, with `U/t=1`, `E/t=1` for Holstein and `E/t=2` for bond SSH. It plots the theorem's bound, not a measurement. `paper/figures/generate_figures.py` generates both figures and their PDF/PNG exports.
- The manuscript and `CITATION.cff` give `davisrens@gmail.com` as the corresponding email. The README byline and manuscript affiliation are unchanged. The data-availability and AI-assistance statements are byte-identical to `origin/main`.
- Restored the pairing, Wick, replacement and atomic hypotheses in the summary tables. Defined the path notation and both plot axes before use; Figure 2 follows its introduction at a paragraph boundary.
- Preserved the bibliography page range as `19 to 49`. CI now checks both en and em dashes in source and extracted PDF text while retaining the replay, manifest, log and link checks.
- Tracked and linked the pinned archive-built PDF. Local builds still write to untracked `_readable/`.

## Statement corrections

None. `origin/main` uses $e^{2mB}$ for the branch sum and $e^{2m}$ for its uniform estimate on $0\le B\le1$. Since $e^{2mB}\le e^{2m}$ on this interval, the estimate is not a typo. The earlier revision's change from $4^m(2m)e^{2m}\le128^m$ to $4^m(2m)e^{2mB}\le128^m$ has been reverted. The branch recursion and all formal statements are unchanged.

## Verbatim theorem-like statement check

Command, from the repository root. The check preserves environment titles, labels and reference targets and ignores only whitespace and statement order:

```sh
python - <<'PY'
from collections import Counter
from pathlib import Path
import re
import subprocess

repo = Path.cwd()
old = subprocess.check_output(['git', '-C', str(repo), 'show', 'origin/main:paper/main.tex'])
new = (repo / 'paper/main.tex').read_bytes()
pattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}', re.S)

def statements(source):
    return Counter((kind, title or '', ' '.join(body.split()))
                   for kind, title, body in pattern.findall(source.decode('utf-8')))

def disclosures(source):
    return re.findall(rb'\\section\*\{(?:Data availability|AI assistance|Funding|Competing interests|Acknowledg(?:e)?ments)\}\r?\n[^\r\n]+', source)

a, b = statements(old), statements(new)
assert a == b, (a - b, b - a)
assert len(disclosures(old)) == 2 and disclosures(old) == disclosures(new)
print('VERBATIM CHECK: PASS (4 statements: 1 theorem, 2 lemmas, 1 proposition; 0 definitions; titles, labels and reference targets retained)')
print('DISCLOSURE CHECK: PASS (data availability and AI assistance byte-identical)')
PY
```

Output:

```text
VERBATIM CHECK: PASS (4 statements: 1 theorem, 2 lemmas, 1 proposition; 0 definitions; titles, labels and reference targets retained)
DISCLOSURE CHECK: PASS (data availability and AI assistance byte-identical)
```

Page count was 15 in the `origin/main` build and 19 in the revised build. The tracked PDF is `paper/main.pdf`, 234,830 bytes, SHA-256 `bbd01e6a841f5a0135ea2349d1664217e971625a57ff211ce2151c8d1efba490`. The build used Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1795861777`; see `BUILD.md`.
