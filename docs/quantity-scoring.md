# Quantity scoring: decision record

The original benchmark intentionally requires exact unit labels. That remains useful for instruction-following but penalizes scientifically equivalent answers. The opt-in quantity scorer separates dimensional mismatch, unknown units, non-finite numbers, missing responses and incorrect numerical results. Relative and absolute tolerances apply after conversion to the reference unit. It does not equate pH with a dimensionless ratio or molar energy with particle energy.

Run from repository root: `python quantity_evaluation.py --responses responses.json --output quantity-report.json`. Input is the existing JSON object keyed by benchmark ID, with numeric value and unit per response. No API is called. The report is separate from the legacy exact-label report; do not compare scores without identifying the scoring version.

## Ownership exercise (pending maintainer completion)
Personally derive five multi-step chemistry problems, record assumptions and worked solutions, independently check each value, and add tests including one wrong-dimension answer and one equivalent-unit answer. Extend the finite registry only after explaining the physical dimension and conversion factor. Record model identity, version, collection date and raw responses if collecting real outputs. Do not include unverified questions in a reviewed benchmark. Significant figures, affine units, arbitrary dimensional algebra and reasoning rubrics remain outside this implementation.
