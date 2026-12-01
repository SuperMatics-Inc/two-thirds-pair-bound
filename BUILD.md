# Readable manuscript build

The source PDF is generated in the untracked `_readable/` directory so the replay repository does not add a binary manuscript release.

- Source: `paper/main.tex`
- Tool: Tectonic 0.17.0
- Pinned epoch: `SOURCE_DATE_EPOCH=1795861777`
- Command, from `paper/`:

  ```sh
  SOURCE_DATE_EPOCH=1795861777 D:/dev/tools/tectonic/tectonic.exe -X compile main.tex --keep-logs --outdir ../_readable
  ```

- Output: `_readable/main.pdf`, 18 pages, 232,373 bytes
- SHA-256: `750572c4fb6ac65615690f3a8ec37f5fa39a75e3192dfc72e2f2c6c9a8441cda`
- `origin/main` source build: 15 pages

Every output page was rendered with PyMuPDF at 2x (1224 x 1584 pixels) and visually reviewed. The TeX log contained no undefined references or overfull boxes. Tectonic exited 0; the host printed a Fontconfig missing-configuration diagnostic, which did not prevent PDF generation.

## Figures

- `paper/figures/history-split.pdf` and `.png`: schematic of the exact path-restoration argument described in the proof appendices; no numerical data are plotted.
- `paper/figures/threshold-bound.pdf` and `.png`: exact threshold formula in Equation (2) of `paper/main.tex`, with `U/t=1`, `E/t=1` for Holstein and `E/t=2` for bond SSH. The curves show the theorem's upper bound, not measurements.
- `paper/figures/generate_figures.py`: generator for both figures.
