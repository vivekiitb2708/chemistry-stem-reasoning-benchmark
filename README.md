# Advanced Chemistry & STEM Reasoning Benchmark

[![Python Tests](https://github.com/vivekiitb2708/chemistry-stem-reasoning-benchmark/actions/workflows/tests.yml/badge.svg)](https://github.com/vivekiitb2708/chemistry-stem-reasoning-benchmark/actions/workflows/tests.yml)

An AI-assisted educational portfolio starter for evaluating numerical chemistry answers against reproducible reference calculations. 120 templated cases span thermodynamics, kinetics, equilibrium, spectroscopy, electrochemistry and stoichiometry. This is not a validated advanced exam or a live-model benchmark.

## ChemLab — interactive scientific evaluation dashboard

**120 numerical questions · 6 chemistry domains · 12 question templates**

Explore category performance and failure modes, filter the benchmark by outcome, attempt questions, inspect reference formulas, and export your session answers as JSON for the Python evaluator. No paid APIs or external dependencies are required for the website.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_ChemLab-08776E?style=for-the-badge)](https://vivekiitb2708.github.io/chemistry-stem-reasoning-benchmark/web/)

### Run locally

From the repository root:

```sh
python -m http.server 8001 --bind 127.0.0.1
```

Open [http://127.0.0.1:8001/web/](http://127.0.0.1:8001/web/).

For public hosting, enable GitHub Pages from main / (root) in repository Settings → Pages. The expected [ChemLab demo URL](https://vivekiitb2708.github.io/chemistry-stem-reasoning-benchmark/web/) will be available after successful deployment.

### Scientific evaluation dashboard

| Domain | Synthetic demo passes |
|---|---:|
| Thermodynamics | 18/20 |
| Kinetics | 18/20 |
| Equilibrium | 20/20 |
| Spectroscopy | 20/20 |
| Electrochemistry | 20/20 |
| Stoichiometry | 20/20 |
| Total | 116/120 |

The four injected failures are a wrong value, wrong unit, invalid number and missing response. These are synthetic scorer checks, not measured LLM performance.

### Architecture

```mermaid
flowchart LR
 A[Question dataset] --> B[Browser playground]
 B --> C[Value and exact unit]
 C --> D[Numerical tolerance check]
 D --> E[Session feedback]
 C --> F[JSON export]
 F --> G[Python evaluator]
 G --> H[Evaluation report]
 H --> I[Benchmark dashboard]
```

The browser uses the same relative and absolute tolerance rule as Python for ordinary finite numbers and exact unit labels. Answers are stored only in memory for the current page session; export before navigating away. Missing answers count as failures in the full benchmark. The public dataset contains reference answers and is not a hidden test. Neither implementation assesses the reasoning process itself.

Run `node web/test.js` with Node.js 22 to verify all 120 reference answers, validation behavior and synthetic report parity. The enhanced CI runs Python and JavaScript checks on Windows and Ubuntu. Browser interaction testing is separate.


## Quick start
Python 3.10+; no third-party packages required. Run from the repository root:

```sh
python generate_dataset.py
python -m unittest discover -s tests -v
python evaluator.py --demo --output report.json
```

On Windows use `py` if `python` is unavailable. The demo deliberately corrupts four oracle-derived responses; 116/120 pass (96.67%). This measures scorer behavior, not AI accuracy. The 26 local tests include twelve known reference calculations and checks of scoring and dataset structure.

## Evaluate supplied responses
`data/prompts.json` contains questions and requested units without answer fields. Collect answers independently, recording model identity, settings, date and collection method. Do not send reference solutions to a model being tested. Save responses as a JSON object keyed by case ID, for example:

```json
{"chem-001": {"value": 232.8, "unit": "kPa"}}
```

Then run `python evaluator.py --responses responses.json --output report.json`. Missing cases count as failures. Unknown IDs reject the submission. Use numeric JSON values, not strings or booleans. Units must exactly match the specified label (use `1` for dimensionless absorbance and `pH` for pH). The scorer uses `math.isclose` with relative tolerance 0.005 (0.5%) and absolute tolerance 1e-8 by default. It records the first applicable failure category: missing response, invalid response, invalid number, wrong unit or wrong value.

## Scientific coverage
| Category | Cases | Reference formulas |
|---|---:|---|
| Thermodynamics | 20 | Ideal gas law; Gibbs energy |
| Kinetics | 20 | First-order decay; half-life |
| Equilibrium | 20 | Strong acid pH; Henderson-Hasselbalch |
| Spectroscopy | 20 | Beer-Lambert; photon energy |
| Electrochemistry | 20 | Nernst; Faraday charge |
| Stoichiometry | 20 | Molarity; limiting reactant |

All inputs are hypothetical and use simplified models and stated constants. Each reference has a formula explanation, not a fully worked proof. Cases are generated deterministically by twelve templates with ten variations each. References: standard general/physical chemistry equations; see [OpenStax Chemistry 2e](https://openstax.org/details/books/chemistry-2e) for background reading. No questions were copied from that text.

## Files
- `generate_dataset.py`: deterministic generation and reference formulas.
- `evaluator.py`: scoring, category reports and CLI.
- `data/benchmark.json`: reference cases and formula explanations.
- `data/prompts.json`: answer-free questions.
- `data/demo_report.json`: synthetic demonstration.
- `tests/test_benchmark.py`: local automated tests.
- `.github/workflows/tests.yml`: CI definition; 26 tests passed on GitHub Actions.
- `LEARNING_GUIDE.md`: walkthrough, interview preparation and independent exercises.

## Limits and next steps
The questions cover foundational numerical chemistry, not advanced organic mechanisms, quantum chemistry or open-ended scientific reasoning. Numerical correctness does not establish reasoning correctness. Exact unit labels reject equivalent representations; no unit conversion or partial-credit reasoning rubric is implemented. Relative tolerance for logarithmic quantities is a simplistic default, not a domain-validated policy. Public, repetitive templates are unsuitable as a hidden generalization benchmark. The generator and reference tests share assumptions; independent manual review is necessary. No real model calls, experimental data, or model comparisons are included. A genuine advanced benchmark requires independently authored harder questions, expert review, held-out variants and measured model runs.

## Contributions
Initial code, synthetic dataset, documentation and tests were generated with AI assistance. Record dated personal changes and independent validation here as you complete the exercises. Do not claim independent authorship or professional client experience based on this starter.


## Continuous integration

All 26 tests passed on Ubuntu in GitHub Actions. The badge above tracks the current workflow; passing tests do not establish real-world model performance or independent authorship.

## Experimental extension

[Add unit-aware numerical scoring and diagnostic reports](docs/quantity-scoring.md). This opt-in extension retains the original benchmark and reports. Personal validation tasks are pending; no new real-model or human results are claimed.
