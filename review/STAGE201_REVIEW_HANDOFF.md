# Stage 201 — independent specialist review handoff

Status: invitation drafts only. No person has been contacted, has agreed to review, or has endorsed the work. Neither conjecture is proved. Reviewers must confirm independence/conflicts; an informal critique is not journal peer review. Author approval of recipients and attachments is required before sending. Start with one invitation per paper, not a bulk mailing.

## Frozen review object

Commit ac32431a5bef4b9bcfc44db4756b9f216148e055 (draft PR #43). Paper I source blob 52980c35e7b2cf4fe7a2ecba69341c161abb03b3, SHA-256 79801f797fbcc1896afda3d662ffb15a0265c5e1446bdc7ac872f8992aa67f18. Paper II source blob b1ebc702cb4d4bcffdccec0c4965125611d717d7, SHA-256 b811cad674f429b271b97705690b03615879007d0ce178f313a71740ff666725. Both are review drafts in English, not submissions. The immutable v1.3.1 remains a separate historical copy.

- Paper I: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/ac32431a5bef4b9bcfc44db4756b9f216148e055/publications/stages191-200-paper-I/manuscript.md
- Paper II: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/ac32431a5bef4b9bcfc44db4756b9f216148e055/publications/stages191-200-paper-II/manuscript.md
- Exact source archive: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/archive/ac32431a5bef4b9bcfc44db4756b9f216148e055.zip
- Cumulative Lean evidence: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46751259174 (245 distinct explicit audits; 244 theorems, one definition). No analytic theorem certified. Two AI-assisted audits do not substitute for a human referee. The second pass reports 64/64 source hashes; no independent local Lean rebuild.
- PDF build workflow: .github/workflows/stage201-review-pdfs.yml, pinned source hashes, two LaTeX passes, page images, text extraction, PDF SHA-256. Do not send an uninspected build as a final manuscript. If the build is not successful, send the frozen Markdown link only in the initial invitation, and ask whether the reader would like the validated PDF after preflight.

## Candidate readers and suitability (not appointments)

Paper I: María Inés de Frutos-Fernández (number theory and formal mathematics; Bonn, professional home page https://mariainesdff.github.io/, last updated 17 February 2026). Alternative Kevin Buzzard (formal proof verification and Mathlib; institutional profile https://profiles.imperial.ac.uk/k.buzzard). Paper II: Lasse Grimmelt (analytic number theory and Goldbach exceptional sets; https://sites.google.com/view/lasse-grimmelt/; joint work arXiv:2508.16400). Alternative Joni Teräväinen (Cambridge; https://www.maths.cam.ac.uk/person/jt945; joint work with Grimmelt). Juho Salmensuu is a focused candidate for the bilinear and prime exponential-sum inputs, via the correspondence channel of DOI 10.1093/qmath/haac008. These contacts are professional public routes, not evidence of availability, independence or approval. Prefer different readers for formal and analytic scopes; disclose that an author's cited work is being checked.

## Draft invitation — Paper I

Subject: Request for a focused review of reflected sieving and Lean verification

Dear Dr de Frutos-Fernández,

I am an independent researcher preparing a working paper on exact reflected sieving for even integers, a three-case Goldbach formulation, and Lean 4 verification of elementary reductions and counting identities. I am not claiming a proof of Goldbach or of the three-case conjecture.

Would you be willing to assess the scope of the formal statements and whether the manuscript distinguishes the verified reductions from the unresolved existence problem? A short critical assessment, or a recommendation of a suitable reader, would be very helpful. The source and reproducibility materials are frozen at the Paper I link above. The pinned CI records 245 distinct axiom audits, but neither a human referee nor an independent local Lean rebuild has yet approved the new draft. ChatGPT and Codex substantially assisted with the work, as disclosed in the manuscript.

There is no obligation to review; I appreciate any guidance you may be able to offer.

Kind regards,
Tomás Sánchez Expósito

## Draft invitation — Paper II

Subject: Request for specialist scrutiny of a signed prime–semiprime balance

Dear Dr Grimmelt,

I am preparing a separate analytical working paper comparing distinct prime pairs with pairs of rough semiprimes at a moving cube-root cutoff. The manuscript proposes an almost-all expansion at arbitrary fixed logarithmic order and, under Dirichlet GRH, a bound O_epsilon(X^(3/4+epsilon)) for the exceptional set of nonpositive signed balances. This is not the ordinary Goldbach exceptional set and is not a universal existence claim.

Your work on exceptional sets and Chen primes is particularly relevant. If your schedule permits, I would value a focused adversarial check of the hybrid character-energy major-arc argument, the exact applicability of the bilinear minor-arc estimate, and the moving-cutoff transfer. The frozen draft and full evidence are linked above. Two AI-assisted technical reviews were favorable, but the manuscript has not received human peer review. AI assistance is disclosed.

A brief identification of the first invalid step or a recommendation of a suitable specialist would be valuable. Please feel free to decline.

Kind regards,
Tomás Sánchez Expósito

## Questions and acceptance criteria

Paper I: exact domain N>=4; 1 not prime; three-case implication not equivalence to strong Goldbach without the boundary H1; N-2p=2q-N is an identity; square-start sieve excludes composites, not small primes; diagonal correction and convolution/no-carry/NTT conditions; 245 distinct audited declarations versus actual scope; independent reproducibility and originality. Ask the reader to cite the first counterexample or incorrect claim and any required revision.

Paper II: candidate C158.1: primitive GRH weighted prime-character estimate, imprimitive/principal extension, hybrid profile and both Parseval identities at fixed q, endpoint term in real-line Plancherel, major-arc integrated square O(Q^2 X^(1/2) log^C X), strict rho<1/4, BV comparison, uniform singular tail, genuine minor sums and Bessel. K166.1: fixed r,A before other exponents, uniform SW at two factor levels, cutoff grid and union cost, nonnegative sandwich, no effective threshold or growing-r arithmetic transfer. K177.1/K183.1/K185.1: continuous moments, endpoint dominance, uniform remainder constants and physical support; do not identify continuous model with integer counts. A favorable review of these statements would not settle O78.1 or O75.1.

Review verdicts should identify exact source revision, claim ID, hypotheses, first gap, repair, evidence and conflicts. Keep correspondence private unless permission to archive it is given. Append only the resulting evidence to the ledger. Do not claim endorsement on silence.

## Literature reconciliation on 2 December 2026

- Gao–Zhao, https://arxiv.org/pdf/2104.09909#page=4, retrieved PDF text, Lemma 2.2 equation (2.3), explicitly assumes primitive character and GRH; its reference [19] points to Iwaniec–Kowalski Theorem 5.15. The v4-specific retrieval and page screenshot failed; the unversioned PDF text was readable. No claim to have separately inspected the monograph page.
- Salmensuu, https://doi.org/10.1093/qmath/haac008, publisher HTML Section 4, rational approximation assumption, Lemma 4.2 proof and Lemma 4.3. At r=1 the pre-specialisation square bound is MU(MU/q+U+q) log(2qU)+M^2 U; product truncation is explicit. The log-range prime bound is also explicit. These are classical inputs, not a review of the project's entire theorem.
- Vaughan's displayed exponential-sum bound was found in the accessible search extract of https://openmaths.org/courses/NT-DIRL/NT-DIRL-14.html, Theorem 4.1; direct reopening failed. The exact monograph page is still a review obligation.
- Zhao, https://arxiv.org/abs/2511.05631v2, revised 23 January 2026, claims E(X)=O(X^(7/10)) with ineffective constant; preprint scope only. Pintz, https://arxiv.org/abs/1804.09084, abstract E(X)<X^0.72 for sufficiently large X.
- New literature leads for Stage 202: Grimmelt–Teräväinen https://arxiv.org/abs/2508.16400 (two Chen primes, not this signed balance); Bhowmik–Grimmelt https://arxiv.org/abs/2607.27282; Pintz–Althöfer https://arxiv.org/abs/2610.15559 (claims a conditional classical exceptional-set exponent; inspect hypotheses and full proof, do not transfer to J). These are abstract-level leads, not verified new bounds for the present problem.
- Parity obstruction: https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/. No deletion-stable average is promoted to pointwise coverage.

## Release gate

Verify the new PDF build, inspect all pages visually, record archived byte hashes and review any warnings; if any gate fails, retain review-draft status and do not claim readiness for journal submission. Preparing invitations is completed; sending and responses are not. No automated publication, merge into main, or promotion of analytical evidence.
