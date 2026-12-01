# Release manifest — working paper v1.3.1

Editorial revision of immutable v1.3, source baseline 77fefd6fc56660d09613304518ee71b2805fd695. Build source commit c50eaf13563c384370c6a0953848073de723b188; [successful run 46723147632](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46723147632), job 142913747453. First build 46722058248 failed on missing lmodern.sty; the second explicitly installed Latin Modern and succeeded. Pandoc 3.1.3; pdfTeX 1.40.25 (TeX Live 2023/Debian); standalone LaTeX compiled twice with halt-on-error and SOURCE_DATE_EPOCH from build commit. PDF: 10 pages, US letter, 366403 bytes. Text extraction confirmed open-status text. The PDF and LaTeX blobs are the exact bytes emitted by the successful build, not a reconstruction of v1.3's historical PDF.

| File | Git blob SHA-1 |
|---|---|
| manuscript.tex | 5e27c66d162125c1c276c79e16c09de40e44dcc2 |
| Sanchez_Conjecture_v1.3.1_EN.pdf | f17857596a247aed49bf9300b866d3708d6016be |

SHA-256 recorded in SHA256SUMS. A visual preflight of the archived PDF remains separate; no claim of independent mathematical review or SSRN/Zenodo publication. The 99 audits refer only to the original manuscript's scope.

## Visual and archive preflight

Run [46723752305](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46723752305), job 142915900583, rendered all ten pages of the archived Git PDF using Poppler. Contact sheets inspected: title, displayed equations, tables, page boundaries and references present; no apparent clipping or overlapping text at overview resolution. The long audit table continues with its heading and total on page 9; this is acceptable for the review copy. No full independent proof review claimed. PDF bytes read back from Git matched the exact CI-emitted base64 chunks. Rebuilds can differ; the archived SHA-256 controls the released bytes.
