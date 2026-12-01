# Readable revision record

## Revision

- Added a plain-language Overview describing the question, result, scope and open linear-in-phonon-energy ceiling.
- Added a Results at a glance table preserving theorem conditions, boundary assumptions and status labels.
- Kept the headline clustering theorem in the main text and moved its technical derivations into the appendices. The other theorem-like statements and mathematical content remain verbatim; proof and method details are organized in Appendices A-H.
- Added `paper/figures/history-split` as a schematic of the exact path-restoration proof construction. Its source is the arguments in Appendices A and B of `paper/main.tex`; it plots no data.
- Added `paper/figures/threshold-bound` from the exact threshold formula in Equation (2) of `paper/main.tex`, with `U/t=1`, `E/t=1` for Holstein and `E/t=2` for bond SSH. It plots the theorem's bound, not a measurement. `paper/figures/generate_figures.py` generates both figures and their PDF/PNG exports.
- Updated the README and citation metadata with the corresponding author email and final manuscript artifact facts. The data-availability and AI-assistance statements were checked against `origin/main` and remain identical.

## Verbatim theorem-like statement check

Command: run the following in the repository after fetching `origin/main`:

```sh
python - <<'PY'
import subprocess, re
old = subprocess.check_output(['git', 'show', 'origin/main:paper/main.tex'], text=True)
new = open('paper/main.tex', encoding='utf8').read()
pattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture)\}(?:\[[^]]*\])?(.*?)\\end\{\1\}', re.S)
def normalized(text):
    text = re.sub(r'\\label\{[^}]*\}', '', text)
    text = re.sub(r'\\(?:eqref|ref)\{[^}]*\}', '<REF>', text)
    return re.sub(r'\s+', ' ', text).strip()
a = [(m.group(1), normalized(m.group(2))) for m in pattern.finditer(old)]
b = [(m.group(1), normalized(m.group(2))) for m in pattern.finditer(new)]
print('origin statements', len(a), [x[0] for x in a])
print('new statements', len(b), [x[0] for x in b])
print('VERBATIM CHECK: PASS (same statement sequence after whitespace/label/ref normalization; positions may move)' if len(a) == len(b) and a == b else 'VERBATIM CHECK: FAIL')
PY
```

Output:

```text
origin statements 4 ['theorem', 'lemma', 'lemma', 'proposition']
new statements 4 ['theorem', 'lemma', 'lemma', 'proposition']
VERBATIM CHECK: PASS (same statement sequence after whitespace/label/ref normalization; positions may move)
```

Page count was 15 in the `origin/main` build and 18 in the readable build. The readable PDF is `_readable/main.pdf`, 232,373 bytes, SHA-256 `750572c4fb6ac65615690f3a8ec37f5fa39a75e3192dfc72e2f2c6c9a8441cda`. The build used Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1795861777`; see `BUILD.md`.
