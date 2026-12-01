# Replay supplement for A two-thirds-power adiabatic bound for electronic pair order

A physicist or computational reader wants to know when slow quantum lattice motion forces local electron-pair correlations to decay. Here $\tau=k_BT$ is temperature, $\beta=1/\tau$, $t$ is the bare hopping, $U$ the phonon relaxation energy, $\Omega$ the phonon energy scale, and $E=t$ (Holstein) or $t+U$ (bond SSH). For two-spin square-lattice Holstein and bond SSH models with independent neutral harmonic phonons, no other electron interactions, and no magnetic fields, the paper proves exponential clustering of fixed finite-support electronic fields with opposite nonzero even charge when $\tau^3\ge2^{25}U\Omega^2[1+\log(1+E/\tau)]$. At fixed positive $t,U$, the unique positive root gives an upper bound of order $\Omega^{2/3}[\log(E/\Omega)]^{1/3}$ on temperatures with algebraic charge-two correlations, both grand canonically and in periodic canonical limits at every density strictly between zero and two electrons per site. The result uses full quantum phonon paths, requires no regular bare Fermi surface, and is not a predicted or measured transition temperature; the linear-$\Omega$ ceiling and any physical lower bound remain open.

![Exact clustering threshold from the paper's formula at $U/t=1](paper/figures/threshold-bound.png)

The curves solve the exact threshold equation in `paper/main.tex` for $U/t=1$. They show the theorem's upper bound, not a measurement.
Readable manuscript PDF: 18 pages, 232,373 bytes, SHA-256 `750572c4fb6ac65615690f3a8ec37f5fa39a75e3192dfc72e2f2c6c9a8441cda`. It was built with Tectonic 0.17.0 using `SOURCE_DATE_EPOCH=1795861777`; the origin version was 15 pages.

| Result | Conditions | Status | Location |
| :-- | :-- | :-- | :-- |
| For Holstein $E=J=t$; for bond SSH $E=t+U$ and $J=t+4096(t+U+\tau)$. Exponential clustering holds when $\tau^3\ge2^{25}U\Omega^2[1+\log(1+E/\tau)]$; its unique positive root bounds temperatures with algebraic charge-two correlations, with decay weight $a=(1+16\beta J)^{-1}$. | Two spin species on periodic nearest-neighbor square tori; independent neutral harmonic oscillators; Holstein site-displacement coupling to density or bond SSH hopping modulated by a bond displacement; positive $t,U,\Omega$; no other electron interactions or magnetic fields; fixed finite-support fields of opposite nonzero even charge. Grand-canonical bound uniform in volume and every real chemical potential; periodic thermodynamic canonical limits along sequences with density strictly between zero and two electrons per site, including coexistence; no regular bare Fermi surface. | proved | Theorem 1 |
| Rare-history cutoff has exponent $2/3$ within a restricted reference method, not in the physical lattice model. | Spinful Holstein atom with hopping set to zero and density coupling to oscillator displacement centered at one electron; fixed positive relaxation energy; cutoff set to a fixed positive multiple of temperature; discarded-history budget fixed strictly between zero and one; either histories whose supremum exceeds the cutoff or quarter-period increments exceeding twice the cutoff; grand-canonical or fixed-occupation ensemble. The limitation requires the paper's fixed reference cutoff, a positive discarded-history bound without compensating signed-determinant cancellations, and uniform auxiliary-reference controls. | proved | Appendix E; proof in Appendix H |
| Finite replay identities and mutation guards. | Exact finite algebraic identities and interval bounds only; the replay does not formalize analytic or thermodynamic arguments. | certified | `replay/RESULT.md` and `replay/linear5/SHARPNESS.md` |
| Linear-in-phonon-energy pairing ceiling remains open. | Fixed positive hopping and relaxation energy in the adiabatic limit; the theorem gives an $\Omega^{2/3}[\log(E/\Omega)]^{1/3}$ upper bound and no physical lower bound. | open | Overview and Appendix E |

Research record: [A two-thirds-power adiabatic bound for electronic pair order](https://supermatics.io/research/two-thirds-pair-bound).

Davis Rens, SuperMatics Inc. ([ORCID](https://orcid.org/0000-0001-5839-5197)).

This repository accompanies the preprint [A two-thirds-power adiabatic bound for electronic pair order](https://doi.org/10.5281/zenodo.24372238). The replay supplement is [10.5281/zenodo.24372242](https://doi.org/10.5281/zenodo.24372242). The source repository is [two-thirds-pair-bound](https://github.com/SuperMatics-Inc/two-thirds-pair-bound). Related prior notes are [Suppression of electronic pair order for slow lattice phonons](https://doi.org/10.5281/zenodo.24366508) and [Pair density matrices and axial helicity for quantum bond phonons on cylinders](https://doi.org/10.5281/zenodo.24369897).

## Scope and evidence

The paper proves exponential clustering of fixed local electronic opposite-even-charge correlations in the spinful square-lattice Holstein and bond Su-Schrieffer-Heeger models with independent harmonic phonons, fixed hopping $t$, and no direct electron interaction above an explicit threshold proportional to $\Omega^{2/3}[\log(E/\Omega)]^{1/3}$, both grand canonically and in periodic thermodynamic canonical states at any interior density. A separate atomic-cutoff sharpness proposition limits the rare-history quadratic-reference method class only. The linear $\Omega$ ceiling remains open, and no claim is made about any material or measured transition temperature.

The replay scripts check finite algebraic identities, constants, and interval bounds by exact rational and interval arithmetic; they do not formalize the analytic or thermodynamic arguments.

| Result | Label | Evidence |
| :-- | :-- | :-- |
| Two-thirds-power adiabatic clustering bound for Holstein and bond SSH | PROVED | `paper/main.tex`, `replay/RIGOR.md`, and `replay/RESULT.md` |
| Finite rational identities, guards, and 8 mutation checks | CERTIFIED | `replay/replay.py --all-mutants` |
| Atomic-cutoff sharpness proposition for the method class | PROVED | `paper/main.tex` (Appendix E; proof in Appendix H) and `replay/linear5/SHARPNESS.md` |
| Sharpness constants, 7 interval covariance points, and 14 mutation checks | CERTIFIED | `replay/linear5/replay.py --all-mutants` |

## Contents and replay

- `paper/` contains the manuscript source and bibliography.
- `replay/` contains the exact-rational certificate and mutation checks (`replay/replay.py`), the companion proof (`replay/RIGOR.md`), and the snapshot for the sharpness proposition (`replay/linear5/`). Note that `replay/linear5/RIGOR.md` is a scope pointer only.
- `CITATION.cff` gives citation metadata. `MANIFEST.sha256` pins the released source tree.
- `paper/figures/` contains the figure source generator and PDF and PNG exports.
- `BUILD.md` records the pinned local PDF build and artifact details.
- `CHANGES-READABLE.md` records the changes and verbatim-check result.

With Python 3.12+, install `mpmath` and run both mutant-checking drivers from their respective directories:

```sh
python -m pip install mpmath==1.4.1
(cd replay && python -B replay.py --all-mutants)
(cd replay/linear5 && python -B replay.py --all-mutants)
sha256sum -c MANIFEST.sha256
```

The manuscript can be built from `paper/` with Tectonic:

```sh
export SOURCE_DATE_EPOCH=1795861777
mkdir -p ../_readable
tectonic -X compile main.tex --keep-logs --outdir ../_readable
```

The GitHub Actions workflow verifies the source manifest, runs both replay scripts with `--all-mutants`, checks prose punctuation, and builds the manuscript with Tectonic. It uploads the resulting PDF as a workflow artifact.

## Licenses and provenance

The replay code and documentation in this repository are licensed under Apache-2.0; the preprint is distributed under CC-BY-4.0 through its Zenodo record.

AI agents generated proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review.
