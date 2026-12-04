# Learning and interview guide

## 1. Follow one case
For 1 mol ideal gas at 280 K in 10 L, P=nRT/V=232.804953304 kPa. The generator stores this numeric reference, unit, formula and tolerance. The prompts export omits the reference. A supplied response of 232.8 kPa passes because its numerical difference is smaller than the allowed tolerance. The same number in Pa fails because the unit differs. The correct answer in Pa would be about 232805 Pa, but the current scorer requires kPa.

## 2. Understand the Python
`build()` loops ten times and appends twelve chemistry cases per iteration. Each case is a dictionary. `json.dumps` serializes dictionaries and lists into portable files. In `score`, check the response structure, then reject nonnumeric or nonfinite values, then check the unit, then compare numbers. Python booleans are subclasses of int, so `type(value) in (int,float)` deliberately excludes them. `math.isclose` accepts if abs(a-b) <= max(rel_tol*max(abs(a),abs(b)), abs_tol). `evaluate` uses Counter to aggregate statuses and defaultdict to group cases. argparse selects demo or external responses. The tests use unittest assertions to compare actual and expected behavior.

## 3. Chemistry checkpoints
- Explain why the ideal gas constant in kPa L/(mol K) has the same numerical value as J/(mol K).
- Derive first-order decay by integrating d[A]/dt=-k[A].
- Explain why entropy in J/(mol K) must be divided by 1000 in the Gibbs calculation.
- Explain the sign of the Nernst logarithm for Q<1.
- Identify the limiting reactant for 6 mol H2 and 2 mol O2: O2, giving 4 mol H2O.

## 4. Interview questions and answers
**What does your benchmark measure?** Numerical answer accuracy and exact requested unit adherence for recorded responses to deterministic chemistry problems.

**Why not exact floating-point equality?** Rounding and binary representation can differ without scientifically meaningful error. Relative and absolute tolerance handle that, although domain-specific tolerances would be better.

**Does the 96.67% demo measure a real model?** No. Four deliberately corrupted oracle-derived responses test the scoring logic; 116 pass.

**How do you prevent leakage?** Export prompts without references, do not provide answers to the evaluated model, and ideally keep a separately authored holdout private. Public templates can still be memorized.

**How do you assess reasoning?** This version does not; a later version could use independently reviewed intermediate-step rubrics and human scoring alongside numerical checks.

**Why use synthetic cases?** They are deterministic and reproducible, but their limited diversity does not establish real-world scientific ability.

## 5. Your independent contributions
1. Run the tests, manually calculate the first twelve questions, and document discrepancies or confirmations.
2. Add a new dilution template (C1V1=C2V2), plus ten variations and hand-calculated tests. Update the expected counts and regenerate the JSON.
3. Implement a domain-specific absolute pH tolerance, write boundary tests, and explain why relative pH tolerance is less intuitive.
4. Add explicit pressure conversion between Pa and kPa, test both correct and incorrect scaled values, and document the policy.
5. Author 20 non-templated multi-step chemistry problems with worked solutions; have another chemistry graduate review them if possible.
6. Collect actual model responses using prompts only; publish model/version/date/settings, category metrics and failure examples. Keep a holdout separate.

Record each contribution in a meaningful Git commit and add a dated contribution log to README. Before interviews, demonstrate one case live and explain the code without reading a script.
