# Replay supplement for A two-thirds-power adiabatic bound for electronic pair order

When do slow quantum phonons force local electron-pair correlations to decay exponentially? For square-lattice Holstein and bond Su-Schrieffer-Heeger (SSH) models, the paper gives an explicit high-temperature region where fixed finite-support electronic fields of opposite nonzero even charge cluster exponentially. In the adiabatic limit $\Omega\downarrow0$ at fixed positive hopping $t$ and phonon relaxation energy $U$, the upper bound on the electronic pairing diagnostic, in energy units, has order $\Omega^{2/3}[\log(E/\Omega)]^{1/3}$, where $\Omega$ is the phonon energy and $E=t$ (Holstein) or $E=t+U$ (bond SSH). The result uses full quantum phonon paths and requires no regular bare Fermi surface. It is not a predicted or measured transition temperature; the linear-in-$\Omega$ ceiling remains open, and the paper supplies no physical lower bound.

![Pairing-temperature upper bound from the exact threshold equation at U/t=1](paper/figures/threshold-bound.png)

The curves solve the exact threshold equation in `paper/main.tex` for $U/t=1$. They show the theorem's upper bound, not a measurement.
[Read the revised manuscript PDF](paper/main.pdf): 19 pages, 234,830 bytes, SHA-256 `bbd01e6a841f5a0135ea2349d1664217e971625a57ff211ce2151c8d1efba490`. It was built with Tectonic 0.17.0 using `SOURCE_DATE_EPOCH=1795861777`; the `origin/main` build was 15 pages.

Here $\tau=k_BT$ is temperature in energy units and $\beta=1/\tau$. The table gives the scope of the bound, the supporting estimates, and the separate atomic method limitation.

| Result | Conditions | Status | Location |
| :-- | :-- | :-- | :-- |
| Exponential clustering holds when $\tau^3\ge2^{25}U\Omega^2[1+\log(1+E/\tau)]$. The unique positive root $\tau_*$ of **equality** bounds $k_BT_{\rm pair}$. The decay weight is $a=(1+16\beta J)^{-1}$ with reference hopping bound $J=t$ (Holstein) or $J=t+4096(t+U+\tau)$ (bond SSH). | Two spin species on periodic nearest-neighbor square tori; independent neutral harmonic oscillators; Holstein site displacement coupled to density or bond SSH hopping modulated by a bond displacement; $t,U,\Omega>0$; no other electron interactions or magnetic fields. The fields are fixed finite-support electronic fields of opposite nonzero even charge. Grand-canonical bound uniform in volume and real chemical potential; periodic thermodynamic canonical limits along any sequence with limiting density strictly between zero and two electrons per site, including coexistence. No bare Fermi-surface assumption. $T_{\rm pair}$ is the supremum of temperatures with algebraic equal-time correlations of a fixed local electronic charge-two field and its conjugate in the thermodynamic limit, allowing oscillatory factors and multiplicative logarithms (zero if the set is empty). | proved | Theorem 1 |
| Uniform weighted covariance, attachment and Wick minor bounds. | Square-torus reference with real symmetric, spin-independent one-particle matrix, nearest-neighbor hopping bounded by $J$ and arbitrary real diagonal. The perturbation is real, continuous, periodic and either diagonal or supported on nearest-neighbor bonds, with coefficients bounded by $1/(64\beta)$. The trace is nonzero. Attachment bounds in either direction hold at fixed times with offsets within one step of the anchors. Minor bounds hold for balanced creator and annihilator legs under unit-diagonal positive-semidefinite interpolation of intervertex contractions. The estimates include ordered coincident times and are uniform in volume, diagonal and history. | proved | Lemma 1, Appendix A |
| Independent local replacement restores the full path law. | Finitely many independent free coordinate or history laws with additive linear electronic couplings and positive-probability good events. No replacement when tail probability is zero. The coefficient identity requires the integrals to exist and the trace identity requires absolute integrability. A pointwise coefficient envelope of norm at most $1/2$ gives an absolutely convergent logarithmic interaction; the norm weights $2m$-leg terms by $128^m$. | proved | Lemma 2, Appendix B |
| The cutoff-probability scale is $(U\Omega^2)^{1/3}$ in the atom; the exponent limits a restricted reference method, not the physical lattice model. | Spinful Holstein atom at zero hopping with centered density coupling (oscillator displacement coupled to occupation minus one), grand canonically or at fixed occupation; sufficiently small phonon energy at fixed $U>0$; cutoff $\kappa\tau$ for fixed $\kappa>0$ and a fixed discarded-history budget strictly between zero and one. With $b(u)$ the full periodic oscillator energy-coordinate path and $v$ that path minus its period average, the bad event is either the supremum of $\lvert v\rvert$ exceeding the cutoff or $\lvert b(\beta/4)-b(0)\rvert$ exceeding twice it. The method requires that reference cutoff, a positive discarded-history activity dominating the bad-event probability without compensating signed-determinant cancellations, and uniformity over auxiliary references including the atom. | proved | Appendix E; proof in Appendix H |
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

- `paper/` contains the manuscript PDF, source, and bibliography.
- `replay/` contains the exact-rational certificate and mutation checks (`replay/replay.py`), the companion proof (`replay/RIGOR.md`), and the snapshot for the sharpness proposition (`replay/linear5/`). Note that `replay/linear5/RIGOR.md` is a scope pointer only.
- `CITATION.cff` gives citation metadata. `MANIFEST.sha256` pins the repository files, including the manuscript PDF.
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

The GitHub Actions workflow verifies the manifest, runs both replay scripts with `--all-mutants`, checks source and PDF text for prohibited punctuation, and builds the manuscript with Tectonic. It uploads the resulting PDF as a workflow artifact.

## Licenses and provenance

The replay code and documentation in this repository are licensed under Apache-2.0; the preprint is distributed under CC-BY-4.0 through its Zenodo record.

AI agents generated proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review.
