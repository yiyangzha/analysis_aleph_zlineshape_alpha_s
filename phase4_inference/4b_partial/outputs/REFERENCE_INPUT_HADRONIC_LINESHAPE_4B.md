# Reference-Input Hadronic Lineshape Validation

Session: `reference_input_hadronic_20260525T`

This Phase 4b artifact implements the corrected three-energy-point
reference-input hadronic path. It does not use the retired v6 row-level
candidate fit. The selected yields come from the fixed-seed 10 percent local
archived hadronic data split. The nominal fit below uses published
Table-21/reference cross sections as the fitted vector, so it is a
published-reference closure of the ISR-template implementation and not an
independent archived-data cross-section validation. The local archived-data
contribution is selected-yield accounting plus the local generated-before
candidate cross-check.

## Provenance

| Input | Provenance | Role |
|---|---|---|
| Fixed-seed selected hadronic yields | `measured_from_archived_data` | Three scan-group data vector |
| Published ALEPH luminosities and effective corrections | `published_external_input` | Cross-section normalization and correction/coverage inputs |
| Local MC generated-before selection candidate | `measured_from_MC` | Hadronic selection/correction validation candidate |
| ISR-convolved Breit-Wigner model | `theory_input` | Reference-input validation shape |
| Fixed ALEPH `M_Z` and `Gamma_Z` | `published_external_input` | Fixed shape parameters; not local measurements |
| CODATA 2018 constants | `theory_input` | Alpha(0) and electron mass in the leading-log radiator |

## Fit Result

The nominal published-reference closure floats only the ISR-template
normalization. A three-point fit with free `M_Z`, `Gamma_Z`, and `sigma0_had`
would have zero degrees of freedom, so it is not used as the validation result.
The fitted normalization is an ISR-template amplitude, not the deconvolved LEP
`sigma0_had` pseudo-observable. Because the effective scale factors are derived
from the same published reference cross sections used in this fit, this closure
cannot distinguish a local normalization bias absorbed by those factors.

| Quantity | Value |
|---|---:|
| ISR-template amplitude [nb] | 44.0908 |
| ISR-template amplitude uncertainty [nb] | 0.0316931 |
| Fixed `M_Z` [GeV] | 91.1885 |
| Fixed `Gamma_Z` [GeV] | 2.4951 |
| chi2/ndf | 4.04865/2 |
| p-value | 0.132083 |
| Covariance used | diagonal published-reference cross-section uncertainties |

	| Scan group | sqrt(s) GeV | Selected | 10 percent lumi nb^-1 | Local candidate nb | Published ref input nb | Model sigma nb | Pull |
| --- | --- | --- | --- | --- | --- | --- | --- |
| low_scan | 89.436 | 12443 | 1.619e+03 | 10.237 | 9.9346 | 9.9211 | 0.47055 |
| peak | 91.234 | 257642 | 1.079e+04 | 31.808 | 30.514 | 30.502 | 0.49135 |
| high_scan | 92.991 | 19046 | 1.806e+03 | 14.046 | 14.17 | 14.234 | -1.8936 |

![Reference-input hadronic lineshape closure. The fitted points are the three published Table-21/reference hadronic cross sections associated with the fixed-seed 10 percent selected-yield rows, and the curve is the leading-log ISR-convolved Breit-Wigner shape with published ALEPH `M_Z` and `Gamma_Z` fixed. The local generated-before candidate is shown only as a cross-check; the fitted normalization is not the deconvolved LEP `sigma0_had` pseudo-observable and not an independent ALEPH official reproduction.](figures/reference_input_hadronic_lineshape_fit.pdf){#fig:reference-input-hadronic-lineshape-fit}

## Local Candidate Cross-Check

Before applying effective Table-21/reference scale factors, the local
generated-before candidate cross sections have fit status
`computed`, chi2/ndf `55.8236/2`,
and p-value `7.55206e-13`. This cross-check shows why the
scale factors are treated as published external inputs rather than as a locally
measured efficiency. The factors are not reusable detector corrections and do
not validate the local generated-before efficiency.

| Scan group | Effective Table-21/reference scale factor | Published-reference-only uncertainty | Local-reference pull |
| --- | --- | --- | --- |
| low_scan | 0.97043 | 0.002813 | 3.2637 |
| peak | 0.95931 | 7.484e-04 | 19.801 |
| high_scan | 1.0088 | 0.0024238 | -1.1934 |

## Guards

- No luminosity is derived from selected event counts.
- Table 21 is not used for tuning, calibration, period mapping, covariance
  construction, or the retired v6 row-level fit. Published reference
  cross-section values are used only as explicit `published_external_input`
  closure inputs for this downscoped path.
- The v6 row-level candidate fit is retired for this active path.
- Local lepton channels, local `R_l`, local `Gamma_l`, local `N_nu`, local
  alpha-s, full unblinding, and Phase 4c remain unauthorized by this artifact.
