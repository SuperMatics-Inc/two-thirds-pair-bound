# Readable manuscript build

The tracked manuscript is [`paper/main.pdf`](paper/main.pdf). Local builds write to the untracked `_readable/` directory without overwriting that copy.

- Source: `paper/main.tex`
- Tool: Tectonic 0.17.0
- Pinned epoch: `SOURCE_DATE_EPOCH=1795861777`
- Command, from `paper/`:

  ```sh
  mkdir -p ../_readable
  SOURCE_DATE_EPOCH=1795861777 D:/dev/tools/tectonic/tectonic.exe -X compile main.tex --keep-logs --outdir ../_readable
  ```

- Local output: `_readable/main.pdf`, byte-identical to `paper/main.pdf` in a clean archive rebuild
- Pinned PDF: 19 pages, 234,830 bytes, SHA-256 `bbd01e6a841f5a0135ea2349d1664217e971625a57ff211ce2151c8d1efba490`
- `origin/main` source build: 15 pages

Every output page was rendered with PyMuPDF at 2x (1224 x 1584 pixels) and visually reviewed. The TeX log contained no undefined references or overfull boxes. Tectonic exited 0; the host printed a Fontconfig missing-configuration diagnostic, which did not prevent PDF generation.

## Figures

- `paper/figures/history-split.pdf` and `.png`: schematic of the exact path-restoration argument described in the proof appendices; no numerical data are plotted.
- `paper/figures/threshold-bound.pdf` and `.png`: exact threshold formula in Equation (2) of `paper/main.tex`, with `U/t=1`, `E/t=1` for Holstein and `E/t=2` for bond SSH. The curves show the theorem's upper bound, not measurements.
- `paper/figures/generate_figures.py`: generator for both figures.
