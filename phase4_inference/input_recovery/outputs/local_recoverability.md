# Local Archive Recoverability

## Executive Status

This targeted recovery pass does not unblock Phase 4b. It found no additional local inclusive/leptonic samples, no authoritative compact-PID or channel-label mapping, and no off-peak detector-level MC. The luminosity/beam-energy blocker remains only partially recovered through the already-transcribed published ALEPH PDF inputs.

No physics results are produced in this artifact.

## Archive Inventory Summary

- ROOT files opened successfully: 47 of 47
- Data `t` entries: 3050610
- MC `t` entries: 771597
- Data Energy metadata: 89.37799835205078 to 93.04399871826172 GeV across 301 rounded values
- MC Energy metadata: 91.19999694824219 to 91.19999694824219 GeV across 1 rounded values
- Non-tree ROOT objects: 1

## Event-Level Recovery Evidence

- Data `nChargedHadrons <= 2` total across `t`: 0
- MC `nChargedHadrons <= 2` total across `t`: 19
- Data exactly-two nonzero-charge, net-zero diagnostic candidates: 0
- `process` top values: `{'-1': 5567573}`
- Data abs/compact `pid` top values: `{'999': 89787475}`
- MC abs/compact `pid` top values: `{'1': 35371881, '999': 22874205, '8': 14756938, '9': 14755148, '3': 2152553, '2': 2088441, '12': 1783680, '11': 1780658, '10': 1775708, '15': 918884, '14': 918229, '13': 868257, '25': 865633, '4': 393933, '5': 312751, '6': 310473, '7': 134934, '59': 119056, '60': 118696, '58': 118687, '61': 118535, '62': 39649, '63': 39649, '16': 37137, '26': 14625, '18': 13129, '21': 8892, '29': 8767, '27': 5772, '19': 5362, '31': 5097, '23': 4905, '22': 1264, '30': 1256, '24': 59, '32': 53}`

The charge-topology count is diagnostic only. It is not a lepton-channel count because the archive still lacks an authoritative ALEPH lepton-ID/PID mapping, selection definition, background estimate, efficiency, and covariance.

## Auxiliary File Search

- Search root: `/sandbox/work`
- External candidate files with relevant name/content terms: 53
- Archive-side candidate files outside `/sandbox/work/jfc`: 0
- Analysis-repo candidate files with relevant terms: 115

No archive-side auxiliary documentation candidate outside the JFC framework/analysis tree supplied a PID/channel/luminosity/MC-composition mapping.

## Blocker Status

### inclusive_or_leptonic_event_samples_or_published_counts: STILL BLOCKED

- No ROOT filenames under /sandbox/work/data or /sandbox/work/mc indicate e, mu, tau, Bhabha, or leptonic channel-specific samples.
- Data `t` entries are 3050610 aftercut records with hadronic-selection pass branches, not an inclusive preselection.
- `nChargedHadrons <= 2` in data `t` totals 0 across all data files.
- Charge-only exactly two nonzero charged, net-zero topology totals 0 diagnostic candidates, but without lepton-ID/PID mapping or selection definitions this is not a channel count.

### validated_channel_labels_or_authoritative_pid_mapping: STILL BLOCKED

- `process` top values are {'-1': 5567573}; no q qbar/e/mu/tau event label values appear.
- The local documentation search found no external ALEPH compact-PID or lepton-ID mapping file.
- Observed `pid` values can be inventoried, but no authoritative local source maps them into validated e/mu/tau/hadronic categories or purity corrections.

### independent_luminosity_and_beam_energy_table_with_covariance: PARTIAL

- Phase 4a already transcribed published ALEPH PDF inputs and nearest-mapped local Energy metadata.
- This local scan found no additional external local luminosity/beam-energy auxiliary file under /sandbox/work.
- The exact local period mapping and full covariance package remain absent locally.

### off_peak_detector_level_mc_or_validated_acceptance_vs_energy: STILL BLOCKED

- Data Energy metadata span 89.37799835205078 to 93.04399871826172 GeV with 301 rounded values.
- MC reconstructed Energy metadata span 91.19999694824219 to 91.19999694824219 GeV with 1 rounded values.
- No off-peak detector-level MC samples or local acceptance-versus-energy correction document were recovered.

### exact_R_l_to_alpha_s_theory_contract: STILL BLOCKED

- This blocker is downstream of a valid R_l measurement.
- The local archive scan did not recover the missing four-channel counting inputs required before the theory contract can be activated.

## Measurement Support Estimate

- four-channel counting R_l: **not_supported_by_current_local_inputs** — No inclusive/leptonic event samples or validated q qbar/e/mu/tau labels were recovered.
- invisible-width N_nu: **not_supported_by_current_local_inputs** — Requires valid visible widths/lineshape inputs; local archive still lacks lepton-channel counts and full covariance/mapping.
- absolute lineshape: **partially_supported_but_blocked** — Published ALEPH PDF inputs are partially transcribed from Phase 4a, but local period mapping/covariance and off-peak MC acceptance support remain incomplete.
- off-peak acceptance corrections: **not_supported_by_current_local_inputs** — MC files are only at the local 91.199997 GeV metadata value; no correction document was found locally.

Phase 4b remains blocked and was not advanced.
