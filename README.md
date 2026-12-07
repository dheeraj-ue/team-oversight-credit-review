# Calibration and Age Allocation Under Limited Credit Review Capacity

Team Oversight ? Project 5 ? Version 06 / software release 0.6.0 (prepared)

This research project compares credit-default prediction models, audits calibration
and group disparities, and simulates allocation of limited human-review capacity.
The primary dataset is UCI Default of Credit Card Clients; Statlog German Credit is
an exploratory secondary benchmark. The analysis addresses five research questions:
model performance and calibration, group disparities and access to review, feature
ablations, review capacity, and sensitivity to simulated reviewer errors.

The notebook compares Logistic Regression and Gradient Boosting, fits calibration
on validation predictions, and uses stratified 60/20/20 partitions (primary seed 42).
Review policies include random, threshold proximity, age-quota uncertainty, and
expected-value allocation. Costs and reviewer behavior are scenario assumptions.
Additions following inspection of v05 are exploratory, as detailed in the notebook.

## Repository contents

| Path | Purpose |
| --- | --- |
| `team-oversight-fair-calibrated-credit-v06.ipynb` | Supplied executed analysis for RQ1?RQ5 and robustness checks. |
| `fairness_review_capacity_results_v06/` | Supplied 17 PDF figures and 27 CSV tables, including provenance, settings, validation checks and a hash manifest. |
| `run_study.py` | Executes a copy of the notebook in a fresh kernel and saves outputs to a separate directory. |
| `requirements.txt` | Recorded analysis versions plus compatible ranges for execution tools. |
| `data/README.md` | Dataset sources, attribution and acquisition instructions. |
| `CITATION.cff` | Software citation metadata. |
| `CHANGELOG.md`, `CONTRIBUTING.md` | Revision history and contribution guidance. |
| `RELEASING.md` | GitHub and Zenodo publication steps. |
| `LICENSE` | MIT license for original project code and documentation. |

## Local setup and execution

The supplied run records Python **3.14.3**. The six analysis-library versions are
pinned from its exported run settings. Supporting-tool versions were not recorded;
this is not a complete lockfile or a claim that the new environment was rerun.

From the repository directory, create and activate an isolated environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Download both original UCI archives into `data/` using [the data instructions](data/README.md).
Then run:

```powershell
python run_study.py --data-dir ./data --output-dir ./run
```

The runner creates `run/team-oversight-fair-calibrated-credit-v06.executed.ipynb`,
`run/fairness_review_capacity_results_v06.zip`, and a fresh `run/results_*/` folder
with tables and figures. A failed execution retains a partial notebook and returns
a nonzero exit code. Existing executed notebooks are protected from overwriting.
The robustness grid involves many model fits; allow time for a complete run.

For interactive execution, run `jupyter lab`, open the source notebook, restart the
kernel and run all cells. Set `CREDIT_DATA_DIR` before starting Jupyter if data live
elsewhere. `CREDIT_CARD_PATH` and `GERMAN_DATA_PATH` can specify individual source
files when discovery is ambiguous; `CREDIT_OUTPUT_DIR` sets the output directory.
Kaggle users can attach both UCI archives and execute all cells on CPU; the archive
is written under `/kaggle/working/`.

## Reproducibility and interpretation

Use an executed notebook and archive from the same completed run. The exported
manifest records SHA-256 hashes for the other result files. Input provenance,
library versions, scenario settings, split fingerprints and validation checks are
exported with the analysis. The supplied aggregate results are retained in Git;
new local runs, raw downloads and virtual environments are ignored.

Historical labels do not establish underlying creditworthiness. Reviewers are
simulated, costs are dimensionless, and group parity in access to review does not
establish parity in error rates. Feature importance describes associations.
Repeated splits reuse the same data; temporal and institutional generalization
remain unmeasured. This is research software and has not been validated for live
credit decisions. See the notebook for the complete limitations.

## License and citation

Original project code and documentation are licensed under [MIT](LICENSE).
Third-party datasets retain **CC BY 4.0** licensing and require their original
attribution; see [data/README.md](data/README.md). The MIT license does not relicense
those datasets. Cite the software using [CITATION.cff](CITATION.cff), and cite both
source datasets when using this analysis:

- Yeh, I. (2009). Default of Credit Card Clients. UCI. https://doi.org/10.24432/C55S3H.
- Hofmann, H. (1994). Statlog (German Credit Data). UCI. https://doi.org/10.24432/C5NC77.

## GitHub and archival release

Repository: https://github.com/dheeraj-ue/team-oversight-credit-review

A Zenodo record and DOI have **not yet been created**. Follow [RELEASING.md](RELEASING.md)
to connect the repository and archive a published GitHub release. Add the real DOI
and badge here and in `CITATION.cff` after Zenodo issues them.
