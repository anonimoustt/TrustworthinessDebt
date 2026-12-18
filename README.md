# Trustworthiness Debt: Detecting Compound Failures of Deployed Machine Learning Models from Runtime Metrics

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GITHUB_USER/REPO_NAME/blob/main/TrustworthinessDebt_Colab.ipynb)

Code and data for the ICML 2027 submission of the same title. Every number, table, and figure of
Sections 4 and 5 of the paper is produced by `python run_all.py`.

The pipeline is generic for learning enabled models. This release evaluates a regression network on radiosonde data; for a classifier, such as a computer vision lane detector, F1 score and the false negative rate of the hazardous class take the place of mean absolute error and unsafe output rate in `tdebt/radiosonde.py`.

A **trustworthiness debt** is the joint degradation of two or more trustworthiness attributes under
one known failure pattern. The debt monitor reports a debt only when every attribute of the debt is
degraded, at least two different metrics support these attributes, and the history event of the
debt (a fine tuning or a domain transfer), if it needs one, is on record.

## The pipeline (Section 3 of the paper)

| Stage | What happens | Where in this repository |
|---|---|---|
| 1. Attribute selection | Seven attributes from four guidance documents (NIST AI RMF, EU AI Act, EASA concept paper, IEEE 7010) | `ATTRIBUTES` in `tdebt/knowledge.py` |
| 2. Metric to attribute links | 22 runtime metrics linked to the attributes they measure; MMD and KS also reach Resilience above a severe level | `LINKS_ALL`, `SEVERE_LINKS` in `tdebt/knowledge.py` |
| 3. Debts | Six debts, each with the attributes that must all degrade and its history event | `DEBTS` in `tdebt/knowledge.py` |
| 4. Detection | The debt rule (Definition 2 of the paper): detected debts and withheld signatures with their reasons | `debt_rule` in `tdebt/rule.py` |
| Inner arc | An attribute of a debt has no applicable metric: add a metric in Stage 2 | edit `LINKS_ALL` |
| Outer arc | Attributes degrade together in a pattern that no debt describes: revisit Stages 1 and 3 | edit `ATTRIBUTES`, `DEBTS` |

## Repository layout

| Path | Content |
|---|---|
| `run_all.py` | runs the tests, the case studies, the experiment, the paper numbers, and the figure |
| `TrustworthinessDebt_Colab.ipynb` | step by step walkthrough for Google Colab: explains each stage, draws the curves behind every result, regenerates Tables 3 to 5, Figure 2, and every number of Section 5, and checks them against the paper |
| `tdebt/knowledge.py` | Tables 1 and 2 of the paper: attributes, metric links, debts |
| `tdebt/rule.py` | the debt rule |
| `tdebt/radiosonde.py` | data, model, the ten metrics, windows, and the injected faults |
| `run_experiment.py` | Section 5: thresholds, held out false alarms, injected faults, and the 15 test windows, for each seed |
| `case_studies.py` | Section 4 and Table 3: four documented failures traced through the debt rule |
| `paper_numbers.py` | recomputes every number of Section 5 from `results/` into `results/paper_numbers.json` |
| `make_figures.py` | Figure 2: degradation map of the 15 test windows (TikZ file for the paper and a PNG preview) |
| `tests/test_tdebt.py` | unit tests: tables, the rule, the history gate, the analytic gradient, the data split |
| `data/` | the 1,000 radiosonde levels and their description |
| `results/` | the outputs behind the paper, committed so they can be inspected without running anything |

## How to run

Locally (Python 3.10 or later):

```bash
pip install -r requirements.txt
python run_all.py            # all six seeds, about 3 minutes
python run_all.py --quick    # main seed only, about 30 seconds
```

In Google Colab: open `TrustworthinessDebt_Colab.ipynb` with the badge above (after replacing
`GITHUB_USER/REPO_NAME` in this file and in the notebook), or upload the notebook to Colab and
upload the repository zip when the notebook asks for it. Then choose Runtime, Run all. The full
run takes about 2 to 3 minutes on a Colab CPU; its last cell compares every regenerated number
with the paper.

The numbers in the paper were produced with the versions in `requirements_exact.txt`. Another
scikit-learn version can train a slightly different network, which changes values in the last
digits; the conclusions do not depend on it, as the six seeds show.

## Where each result of the paper comes from

| Paper | Output |
|---|---|
| Table 3 (case studies) | `results/cases.json` |
| Setup numbers: band 4.4 C, mean absolute errors, shares inside the band, 220 and 462 windows | `results/paper_numbers.json`: `guarantee_band_C`, `mae_C`, `within_band`, `held_out_windows`, `final_windows` |
| Per metric crossing rates and the KS remark | `per_metric_crossing_main`, `final_thresholds`, `final_severe` |
| Table 4 (false positive rate, false negative rate, precision, F1) | `detection`, `detection_windows`; false alarms per seed in `false_alarm_counts_main`, `false_alarms_seeds_mean`, `false_alarms_seeds_sd` |
| Table 5 (injected faults) | `faults` (mean and standard deviation over seeds) and `results/faults.csv` (one row per window) |
| Faults of one attribute with Safety degraded (1,280 windows, 88.4% without a debt); missed Capability Loss with no Reliability metric (93.5%) | `one_attribute_correctness_and_safety`, `missed_CL_3_5_no_reliability` (the notebook, Part 10) |
| Figure 2 and Section 5.4 (real drift) | `test_groups_*` and `test_debts_by_seed`; `results/figures/test_windows.tex` and `.png` |

## Data

The data are 1,000 levels of IGRA version 2 soundings from Cape Canaveral (station USM00074794),
NOAA National Centers for Environmental Information, doi:10.7289/V5X63K0Q. See `data/README.md`.

## License

MIT, see `LICENSE`.
