# F-07 — direct repository follow-up (2026-12-30)

The independent auditor could not access the Actions API and did not find a reachable branch for the pinned commit. The author-side follow-up inspected the GitHub REST API through the connected GitHub integration on 2026-12-30. These observations supplement, not overwrite, the auditor's report.

- Repository: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3
- Observed branch: `verification/semiprime-v3-stage13`, head `c9770a26c72971b69d5b17e04d9c7d4443731174`.
- Installed workflow at that commit: `.github/workflows/stage13-model.yml` (model replay only). The broader `stage13.yml` is still a draft, not an installed or executed workflow.
- Run: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52798862490 ; head branch and SHA agree with the above; status `completed`, conclusion `cancelled`.
- Job 163430846691 (`lean`): completed/cancelled. Job 163430847140 (`smt`): completed/cancelled. No successful remote gate is claimed; local Stage13 replay and the qualified independent audit are separate evidence.
- The main LEDGER blob observed: `aa634f1a082dfeb230a456f21717096225424b26`, unchanged from the audited reference. The branch is not merged into main.
- No write, branch update, workflow dispatch or merge was performed during this follow-up. Future hosted CI replay is open.

This records the observed state at inspection time, not a guarantee of future branch reachability. Preserve commit and blob identifiers when citing these files.
