# Reproducibility manifest
Base: f50bd4343f03839b49fde354c12126e3688bb931.
Source corrected commit: 1361d42d56aaa315e407ee4eaf14c63a3bb7f269.
Local Python run completed; byte-level SHA-256:
83c1ec4f5400c6319546b93049a6412e62a0bbeda93940488823abd31e20ce70  verify_hybrid.py
9a9d49d6ece1f210c4497e4c8ba6d74cc439cb06239756cbcfc48bb47ba8fb63  Verification.log
Git blobs from local execution: d7ff8d0597e2657b1347417c0f04a50c9231c2d1 and 6bfa0110ebaa4b549b736594c3b462b123b598b7.
Run: python3 verify_hybrid.py. Exact finite calculations, Python standard library. No analytic proof inferred from tests. Successful CI run [46711298141](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46711298141), job 142871193852, exact certified source commit 1361d42d56aaa315e407ee4eaf14c63a3bb7f269. All 11 new theorem audits passed, 212 total explicit audits (211 theorem audits and one definition); only propext, Classical.choice and Quot.sound. All historical SHA-256 checks passed. ThreeCaseWheel.lean SHA-256: 69e6558f158c60df6237856754ce9fd2a2f67008c2e8c38bffc4227cabfdfd84. First run 46710765290 rejected two congruence projections and an unused binder warning; fixed without weakening any audit. Python script and log Git blobs on the research branch match the locally executed bytes.


## Selected original CI audit lines
```
2026-12-01T18:10:09.4729192Z ThreeCaseCoverage.lean: OK
2026-12-01T18:10:09.4729654Z ThreeCaseSieve.lean: OK
2026-12-01T18:10:09.4733155Z ThreeCaseIntersections.lean: OK
2026-12-01T18:10:09.4733797Z ThreeCaseExceptional.lean: OK
2026-12-01T18:10:09.4734260Z ThreeCaseObstruction.lean: OK
2026-12-01T18:10:09.4735328Z ThreeCaseResidualCounting.lean: OK
2026-12-01T18:10:09.4735817Z ThreeCaseSignedBalance.lean: OK
2026-12-01T18:10:09.4736113Z ThreeCaseBalanceDeficit.lean: OK
2026-12-01T18:10:09.4736391Z ThreeCaseBalanceCoverage.lean: OK
2026-12-01T18:10:09.4736674Z ThreeCaseRefinedBalance.lean: OK
2026-12-01T18:10:09.4737173Z ThreeCaseFactorCounting.lean: OK
2026-12-01T18:10:58.8032588Z 'ThreeCaseWheel.local_count' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8064303Z 'ThreeCaseWheel.lift_card' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8065419Z 'ThreeCaseWheel.lift_subset' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8066508Z 'ThreeCaseWheel.lift_step_count' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8067485Z 'ThreeCaseWheel.wheel_index_complete' depends on axioms: [propext]
2026-12-01T18:10:58.8068393Z 'ThreeCaseWheel.wheel_index_unique' depends on axioms: [propext, Quot.sound]
2026-12-01T18:10:58.8069329Z 'ThreeCaseWheel.wheel_filter_safe' depends on axioms: [propext, Quot.sound]
2026-12-01T18:10:58.8070401Z 'ThreeCaseWheel.wheel_index_membership' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8071548Z 'ThreeCaseWheel.wheel_index_clipped' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8072633Z 'ThreeCaseWheel.affine_root' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:58.8073870Z 'ThreeCaseWheel.roots_coincide' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:10:59.0480748Z ThreeCaseWheel: 11 audits PASS
2026-12-01T18:10:59.0481354Z PASS: 212 audits; only Classical.choice, Quot.sound, propext permitted.
2026-12-01T18:10:59.0536392Z ThreeCaseCoverage.lean: OK
2026-12-01T18:10:59.0536888Z ThreeCaseSieve.lean: OK
2026-12-01T18:10:59.0537350Z ThreeCaseIntersections.lean: OK
2026-12-01T18:10:59.0537874Z ThreeCaseExceptional.lean: OK
2026-12-01T18:10:59.0538344Z ThreeCaseObstruction.lean: OK
2026-12-01T18:10:59.0538801Z ThreeCaseResidualCounting.lean: OK
2026-12-01T18:10:59.0539309Z ThreeCaseSignedBalance.lean: OK
2026-12-01T18:10:59.0539777Z ThreeCaseBalanceDeficit.lean: OK
2026-12-01T18:10:59.0540267Z ThreeCaseBalanceCoverage.lean: OK
2026-12-01T18:10:59.0540603Z ThreeCaseRefinedBalance.lean: OK
2026-12-01T18:10:59.0540889Z ThreeCaseFactorCounting.lean: OK
2026-12-01T18:10:59.0658495Z 69e6558f158c60df6237856754ce9fd2a2f67008c2e8c38bffc4227cabfdfd84  /home/runner/work/Goldbach-conjecture-investigation-base-3/Goldbach-conjecture-investigation-base-3/formalization/ThreeCaseWheel.lean
2026-12-01T18:10:59.0659794Z PASS: clean compilation, 212 explicit axiom audits, source integrity verified.
```
