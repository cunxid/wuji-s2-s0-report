m8 completed one reviewed five-seed fit and remains sealed, exploratory and unqualified. The fit used all 307 development references / 162,188 rows: fit 174 (124 positive / 50 negative), stop 58 (32 / 26), calibration 75 (52 / 23). All 165 qualification references remain unmeasured and were not loaded. No reseed, recalibration, promotion or extra fit occurred.

Preflight and completed-candidate validation passed. Runtime, frozen declaration, nine eligible shards, all references/source recordings/meshes, 12 raw archive shards and explicit seven-row exclusion inventory matched their reviewed hashes before and after fitting. The inherited roles and original raw shards remain unchanged.

Seeds 0–4 stopped after 3,201 / 3,001 / 3,201 / 3,201 / 3,201 steps; stopping-window NLL was 0.2323 / 0.2067 / 0.2353 / 0.2211 / 0.2296. Limits remained 20,000 steps and 10 minutes per member. Fit exit was 0. The log-write interval was 101.606 seconds. Sampled trainer RAM/GPU peaks were 2,157.45 / 1,844 MiB, and minimum sampled available RAM was 21,650 MiB. These sparse samples are lower bounds on full-run peaks; individual seed completion times were not captured because the completion lines were observed together after exit.

The sealed endpoint-map minima are 1/3, 1/4, 1/2, 0, 0; all maxima are 1. The conservative ensemble outer range is [13/60 = 0.21666666666666665, 1]. Therefore this range check establishes neither a deterministic decision-count obstruction nor qualification. It does not prove all bound values are attainable by a common trajectory. Thresholds remain F < 0.3 and F >= 0.7, with at least 20 decisions in each direction required for qualification.

Static checker attempt01 stopped on an inherited equal-output requirement at duplicate inputs. This is a checker limitation, not a measured model failure. Seed 2 contains one duplicate input with outputs 0.875 and 1.0. Attempt02 preserved every knot and checked installed np.interp at exact knots, adjacent representable values, endpoints and distinct-interval interiors; all outputs stayed within the conservative ordinate bounds. The failed and successful commands, scripts, logs and exits are retained, and the limitation was ledgered. Neither check constructed a Scorer, ran a network/native job, nor read qualification outcomes.

Existing in-sample calibration diagnostics are weak: AUROC 0.64; accepted accuracy 78.0% over 41 decisions; rejected accuracy 33.3% over 6; top-1 66.7% across 3 groups; maximum bin gap 0.317. These are diagnostics on the calibration partition used to fit maps, not held-out qualification results. The range improvement over m7 does not establish useful F quality. Qualification remains deferred pending root review, and active F remains unchanged.

Model SHA256: 6f2c8751e698c24c38cf789ae1ba7d1c2d3158749bebf853075e8cf9c6e85dfc
Candidate seal SHA256: 9d0e7ef52ba05b1d984849f7c355ca8dd18744a8b975e968e81d9ecc56abbed3
Frozen split SHA256: d390c516aa75b860b75db165d0090c64f0021a7c1e72cf8a16ed700d3ef54c45
Static-bound receipt SHA256: 00001bb43d2309c9b879667141e049a82a8413fc3af515943ee4108de1671331

Heavy reservation explicitly released at 2026-12-14T08:17:55.479655+00:00, after worker exit and a successful free-lock check. Exact receipts: candidate_seal.json, prequalification_bound.json, exit.json, completed_candidate_check_exit.json, static_bound_attempt02_exit.json, reservation_release.json.
