# Phase 1 Scope-Reopen Critical Re-Review Log

Date: 2026-05-24 UTC

Role: focused Phase 1 critical re-reviewer.

Process limitation: repository instructions require analysis subagents to run
with `model: "opus"`, but this tool exposes no opus/model override. This
focused re-review used the inherited model available in the interface.

## Scope

Re-checked only the prior A/B findings from
`phase1_strategy/review/critical/phase1_scope_reopen_critical_review_20260524T.md`
after fix commit `4ff0d0a`.

Read:

- `phase1_strategy/review/critical/phase1_scope_reopen_critical_review_20260524T.md`
- `phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md`
- `COMMITMENTS.md`
- `phase1_strategy/logs/fixer_scope_reopen_strategy_20260524T.md`
- `conventions/extraction.md`
- `conventions/unfolding.md`

## Checks Performed

- Verified A1 by checking that the replacement thrust/event-shape path is
  support-only and that every measurement candidate under this addendum remains
  `requires_new_phase1_addendum` with `approved_for_phase4a = false`.
- Verified A2 by checking all six hadronic lineshape blockers for concrete
  artifacts, machine-readable status names, source requirements, quantitative
  validation gates, failure consequences, covariance PSD/condition/full-
  covariance requirements, and ISR/ZFITTER-equivalent fit requirements.
- Verified A3 by comparing the revised extraction and unfolding convention
  tables against the convention files for row-by-row branch/status/test/artifact
  coverage.
- Verified B1 by checking that the addendum includes a D1-D22 supersession map
  and that `COMMITMENTS.md` matches the support-only D22 interpretation.
- Verified C1 by checking that event-shape support source targets are exact.

## Commands

The first pixi text audit used line-contiguous exact strings and failed on
markdown wrapping, not on missing content. It was rerun with whitespace
normalization.

Passed:

```bash
pixi run py - <<'PY'
from pathlib import Path
import logging
import re

logging.basicConfig(level=logging.INFO, format='%(message)s')
log = logging.getLogger('critical_rereview_checks')

addendum = Path('phase1_strategy/outputs/STRATEGY_SCOPE_REOPEN_20260524T.md').read_text()
commitments = Path('COMMITMENTS.md').read_text()
addendum_norm = re.sub(r'\s+', ' ', addendum)
commitments_norm = re.sub(r'\s+', ' ', commitments)

required_addendum_needles = [
    'This addendum does not approve or fully define any replacement thrust, moment, restricted, calibrated, or different event-shape measurement.',
    'Any actual replacement event-shape measurement must receive a new fully specified Phase 1 addendum and review',
    'measurement status `requires_new_phase1_addendum`',
    '`approved_for_phase4a` | Must be `false` under this addendum.',
    '`exact_local_period_and_luminosity_denominator_mapping`',
    '`correction_background_applicability`',
    '`full_generated_to_selected_efficiency`',
    '`offpeak_acceptance_or_detector_mc`',
    '`full_fit_covariance`',
    '`isr_convoluted_fit_implementation`',
    'PSD with minimum eigenvalue >= `-1e-10 * max(diagonal)`; condition number < 1e10',
    'full-covariance chi2 is reported',
    'ISR convolution enabled and reproduction on published ALEPH/LEP source inputs',
    '| Convention item | Active branch | Status | Acceptance test | Downstream artifact |',
]
missing = [needle for needle in required_addendum_needles if needle not in addendum_norm]
if missing:
    raise SystemExit(f'addendum missing required needles: {missing}')

for label in range(1, 23):
    if f'| D{label} |' not in addendum:
        raise SystemExit(f'addendum supersession map missing D{label}')
    if f'D{label}:' not in commitments:
        raise SystemExit(f'COMMITMENTS.md missing D{label}')

blocker_rows = re.findall(r'\| `([^`]+)` \| `([^`]+)` \| `([^`]+)` \|', addendum)
expected_blockers = {
    'exact_local_period_and_luminosity_denominator_mapping': 'period_lumi_mapping_passed',
    'correction_background_applicability': 'correction_background_applicability_passed',
    'full_generated_to_selected_efficiency': 'generated_to_selected_efficiency_passed',
    'offpeak_acceptance_or_detector_mc': 'offpeak_acceptance_passed',
    'full_fit_covariance': 'fit_covariance_passed',
    'isr_convoluted_fit_implementation': 'isr_fit_contract_passed',
}
found = {blocker: status for blocker, _artifact, status in blocker_rows}
for blocker, status in expected_blockers.items():
    if found.get(blocker) != status:
        raise SystemExit(f'blocker {blocker} status mismatch: {found.get(blocker)} != {status}')

for phrase in [
    'D22 is support-only',
    'No replacement thrust, moment, restricted, calibrated, or different event-shape measurement is approved',
    'approved_for_phase4a = false',
    'new fully specified Phase 1 addendum/review',
]:
    if phrase not in commitments_norm:
        raise SystemExit(f'COMMITMENTS.md missing {phrase}')

log.info('focused critical re-review text checks passed')
PY
```

Output:

```text
focused critical re-review text checks passed
```

Passed:

```bash
git diff --check
```

## Result

Focused re-review verdict: **PASS**.

No new A/B findings were identified within the requested focused scope.

Human gate remains **blocked**. Phase 4c remains **not authorized**.
