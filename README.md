# Decision-preserving pruning for readout-aware qubit mapping

Reproducibility artifact for the manuscript **Decision-preserving pruning for
readout-aware qubit mapping** by Qiannan Ge, Beijing Jiaotong University.

The work studies exact readout-score preservation when pair-statistic
calculations are skipped before or during Pauli propagation. It does not use a
quantum processor. All mapping, timing and output-quality results are produced
locally from frozen candidate pools and historical calibration models.

## Contents

- `paper/main.pdf`: manuscript PDF.
- `artifacts/TJSC-source.zip`: LaTeX source, bibliography, class files and figures.
- `artifacts/TJSC-data.zip`: code, inputs, calibration profiles, frozen choices,
  simulation records, timing records, figures and QA reports.
- `artifacts/TJSC-Figures.zip`: all seven figures in PDF, SVG, PNG and TIFF.
- `deposit/zenodo.json`: metadata prepared for Zenodo deposition.
- `SHA256SUMS`: checksums for the distributed files.

Third-party papers used for attribution review are not redistributed.

## Environment

The recorded runs used Python 3.13.5, Qiskit 2.4.2, Qiskit Aer 0.17.2,
Qiskit IBM Runtime 0.47.0, NumPy, Matplotlib and Mapomatic 0.14.0. Logical
inputs were generated with MQT Bench 2.4.0 and Qiskit 2.6.3 in a separate
environment. No quantum processor was accessed.

## Reproduce recorded checks

Extract `artifacts/TJSC-data.zip` in a directory that contains sibling folders
`mapping_check/` and `paper1/`. From `paper1/round18`:

```text
python -B verify18.py
python -B test_bound.py
python -B audit_attribution.py
python -B similarity_audit.py
```

From `paper1/round19`:

```text
python -B verify19.py
python -B analysis19.py runB
```

From `paper1/round18/TJSC`:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Figure rendering is performed by `paper1/round18/journal_figures.py` and
`paper1/round19/journal_figure19.py`. Both scripts include the explicit panel
alignment gate. Collision, text-size and alignment reports are stored under
`paper1/round18/qa_nature/` and `paper1/round19/qa_nature/`.

## Licenses

Original source code is released under the MIT License in `LICENSE`.
Original data, documentation and figure assets are released under CC BY 4.0
as described in `DATA_LICENSE.md`. Third-party components retain their own
licenses as listed in `THIRD_PARTY_NOTICES.md`.

## Citation

Use `CITATION.cff` or cite the Zenodo DOI after the deposit is published. The
GitHub release is `https://github.com/Conan-Ge/decision-preserving-readout-pruning`.
