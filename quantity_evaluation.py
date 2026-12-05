"""Opt-in numerical scoring with a finite, explicit unit registry.

No inference from free-form reasoning; pH is a distinct logarithmic scale.
The legacy exact-unit benchmark and its stored report are unchanged.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

# (dimension, factor to the selected base unit). Only linear scales are allowed.
UNITS = {
    "Pa": ("pressure", 1.0), "kPa": ("pressure", 1000.0),
    "MPa": ("pressure", 1e6), "bar": ("pressure", 1e5),
    "J/mol": ("molar_energy", 1.0), "kJ/mol": ("molar_energy", 1000.0),
    "mol/L": ("concentration", 1000.0), "mmol/L": ("concentration", 1.0),
    "mol/m^3": ("concentration", 1.0),
    "s": ("time", 1.0), "min": ("time", 60.0), "h": ("time", 3600.0),
    "pH": ("pH", 1.0), "1": ("ratio", 1.0),
    "eV": ("particle_energy", 1.602176634e-19),
    "J": ("particle_energy", 1.0),
    "V": ("potential", 1.0), "mV": ("potential", 0.001),
    "mol": ("amount", 1.0), "mmol": ("amount", 0.001),
}


def finite_number(value: Any) -> bool:
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def diagnose(case: dict, response: Any) -> dict:
    if response is None:
        return {"result": "missing_response"}
    if not isinstance(response, dict):
        return {"result": "invalid_response"}
    value, unit = response.get("value"), response.get("unit")
    if not finite_number(value):
        return {"result": "invalid_number"}
    if not isinstance(unit, str) or unit not in UNITS:
        return {"result": "unknown_unit"}
    target = case["unit"]
    if target not in UNITS:
        raise ValueError(f"Unregistered reference unit: {target}")
    dim, factor = UNITS[unit]
    target_dim, target_factor = UNITS[target]
    if dim != target_dim:
        return {"result": "dimension_mismatch"}
    # Compute in reference units so absolute tolerance retains its meaning.
    converted = value * (factor / target_factor)
    if not finite_number(converted):
        return {"result": "conversion_overflow"}
    expected = case["expected"]
    if not finite_number(expected):
        raise ValueError("Non-finite reference value")
    passed = math.isclose(converted, expected, rel_tol=case["rtol"], abs_tol=case["atol"])
    error = converted - expected
    return {"result": "pass" if passed else "wrong_value",
            "converted_value": converted, "reference_unit": target,
            "absolute_error": abs(error) if finite_number(error) else None,
            "unit_conversion": unit != target}


def evaluate_quantities(cases: list[dict], responses: dict) -> dict:
    if not isinstance(responses, dict):
        raise ValueError("Expected responses keyed by case ID")
    ids = {c["id"] for c in cases}
    if len(ids) != len(cases) or set(responses) - ids:
        raise ValueError("Duplicate case IDs or unknown response ID")
    rows = [{"id": c["id"], "category": c["category"],
             **diagnose(c, responses.get(c["id"]))} for c in cases]
    groups = defaultdict(list)
    for row in rows:
        groups[row["category"]].append(row)

    def summary(items: list[dict]) -> dict:
        counts = Counter(r["result"] for r in items)
        return {"total": len(items), "passed": counts["pass"],
                "accuracy": counts["pass"] / len(items) if items else None,
                "outcomes": dict(sorted(counts.items()))}

    return {"scoring_version": "quantity-v1", "source": "supplied responses; provenance unverified",
            "overall": summary(rows), "by_category": {k: summary(v) for k, v in sorted(groups.items())},
            "cases": rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--responses", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    cases = json.loads((Path(__file__).parent / "data/benchmark.json").read_text(encoding="utf-8"))
    report = evaluate_quantities(cases, json.loads(args.responses.read_text(encoding="utf-8")))
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
