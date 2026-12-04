# The Sánchez Conjecture — working paper v1.3

**Tomás Sánchez Expósito · Independent researcher · 1 December 2026**

**[Read the complete manuscript](manuscript.md)**

This is a public research preprint and reproducibility snapshot through Stage 86, not a proof of universal coverage. The proposed name refers specifically to the author's inclusive three-case conjecture.

## Contents

- [Manuscript](manuscript.md): complete argument, proof status, citations, and AI disclosure.
- [Evidence archive](evidence/): original text deltas, source code, logs, and manifests for Stages 78–80, the Stage 82 continuations, and Stages 85–86.
- [Formal verification](../../formalization/): five mathematical modules and the additional Stage 77 audit module. The independently certified source commit is bdcb82691fe89f5615ff3648035534ac52d12ba9. [CI run](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628).
- [Stage 81 report and ledger](../../results/stage81/).
- [Selected CI audit output](CI_AUDIT_EXTRACT.log): dated lines extracted from the original job log, not a new compiler run.
- [Canonical LEDGER](../../LEDGER.md), preserving the earlier register.
- [Previous v1.2 archive](../2026-11-23-ssrn-v1.2/).
- [SSRN preparation record](SSRN_SUBMISSION.md).

## Reproduction

The archived text files were matched to their original Git blob identifiers. See [GIT_BLOB_MANIFEST.tsv](GIT_BLOB_MANIFEST.tsv). Historical manifests refer to original CoCalc workbench filenames and directories; the current evidence archive reorganises those text files by stage. Original Stage 78 and 79 report PDFs are not included here; their results are consolidated in the manuscript and their original hashes remain in the manifests. The historical reports retain their original contemporaneous status wording; the current independent CI evidence supersedes pending compilation statements.

For the formal build, follow the instructions in [formalization](../../formalization/). In each evidence directory, run the archived Python scripts; the parity script requires NumPy. Build the C++ checks with g++ -O3 -std=c++17 and run them. The 100,000-target experiments are finite only. Exact rational checks in Stages 85–86 are tests of local algebra, not certificates of the asymptotic proofs.

Build the English PDF from the Markdown source with Pandoc and a LaTeX installation:

    pandoc manuscript.md -o Sanchez_Conjecture_v1.3_EN.pdf --pdf-engine=pdflatex -V colorlinks=true -V linkcolor=blue -V urlcolor=blue -V documentclass=article

The English PDF prepared for SSRN has nine pages. Local PDF SHA-256: f0abdc3716a09148da49c97b6b74943b7ef2c8b1e6c2327c5067aa2800e63626. The reproducible public manuscript source is included here; this particular locally built PDF is not itself a Git object in the archive. Rebuilds can differ in PDF metadata.

## Status

The mathematical research is public on GitHub. SSRN submission is a separate authenticated action and is not confirmed. No new DOI, abstract ID, screening acceptance, journal peer review, or universal proof is asserted.
