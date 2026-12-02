# Block 8001–9000 — Chen-to-cube-cutoff transfer audit

Base 323ca70fde333afaafeaf164e25f516289ff9eaa (PR #60), inherited LEDGER blob 1102e67a79ecb1dcfc4c7c687ce1c796202d7be1. L0–L1 and L3 known-input application, bounded audit of potential L4 route. Ten grouped research/disposition windows, not 1000 separately performed stages. Five deliverables including the Spanish PDF (two sources, log, report, PDF), plus append-only ledger delta. One successful exact local suite. No independent complete analytic review or new Lean certification.

## A8100.1 — novelty and review gate

Read inherited ledger, K204.1/K216.1/O221.1 and A205.1 (ratio intersection and separate support nonemptiness), K4200.1–K5600.1 (moving cutoff losses), K6400.1–K6600.1, G7500.1/G7900.1 and Paper I r1 (blob 13387c31b912deeb12061d4286187c639f95f321). These do not supply a lower bound for the intersection of genuine prime supports. No reprise of those identities as new results. New bounded question: does a published unrestricted Chen count lower bound transfer to the cube-root sieve by subtracting discarded mixed pairs on H? In particular, is the discarded count uniformly O(C(N)N/log^2 N)? The first missing universal theorem is O78.1; O75.1 and O951.1 remain open. Zero recorded reviews on PRs #52, #53 and #60 at inspection. No new external audit supplied; no inference about private reviews. Do not reopen blocked dependent analysis.

Runbo Li, On Chen's theorem, Goldbach's conjecture and almost prime twins II, Mathematical Reports 28(78) (2026), 39–61, DOI 10.59277/mrar.2026.28.78.1.2.39. Journal PDF https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf : pp.39–40 inspected as text and page images. Theorem 1.1 states D_{1,2}(N)>=1.9728 C(N)N/log^2 N for sufficiently large even N, counting prime first summands and complements with at most two prime factors counted with multiplicity. C(N)=C2*product_{odd ell|N}(ell-1)/(ell-2), C2=product_{ell>2}(1-1/(ell-1)^2) (without factor 2). The ordered prime-pair conjectural coefficient is 2 in this normalization; D_{1,2} is NOT that count. arXiv:2405.05727v4 HTML, section 3, uses weighted sieve cutoffs N^(1/11.49) and N^(1/6.18), not the cube-root sieve in this project. Scope inspection only, no full review of Li's proof and no claim of latest/best constant. Other source: Bordignon–Johnston–Starichkova, arXiv:2207.09452 abstract, explicit Chen p+P2. No new lower bound from these statements for the cube-root survivors. Classical inputs directly consulted: Kedlaya, Notes on Analytic Number Theory, Theorem 4.12 (fixed-modulus PNT), https://kskedlaya.org/ant/chap-primes-in-ap.html ; Teitler, Mertens' Theorems, https://zteitler.github.io/analytic-number-theory-notes/sec-mertens.html . Scoped literature comparison, no exhaustive priority claim for the elementary aggregate below.

## K8200.1 — exact scope bridge

For N in H, N>=8, let z=floor((N-3)^(1/3)), Omega count prime factors with multiplicity, and P^-(b) the smallest prime factor of b>=2. Define D(N)=#{p prime:2<=p<=N-2,1<=Omega(N-p)<=2}. For H there is no p=N-1 with complement 1, so that possible P2 convention does not matter. Set Q(N)=#{p odd prime:Omega(N-p)=2, P^-(N-p)>z}, and B(N) the same count with P^-(N-p)<=z. Domain p<=N-3 implicit for odd p and complement >=2. epsilon_2(N)=1 if 1<=Omega(N-2)<=2, else 0. For even N>=8, p=2 cannot give a prime pair, but can give an even semiprime complement. Since N/2 is composite on H, the ordered prime-prime count is 2R(N), with no diagonal. Thus exactly
D(N)=2R(N)+Q(N)+B(N)+epsilon_2(N).
The square-start sieve keeps odd primes, and the surviving odd semiprime complements have least factor >z; equality P^-<=z is equivalent to (P^-)^3<=N-3. Q(N)=PS+SP in Paper I's unordered size-labelled classes, with each mixed pair counted once here. No new cube classification. The unrestricted Chen statement controls the left side, not 2R+Q alone. Even an independent lower bound on 2R+Q would still need separation of Q from 2R. No claim that Q is small.

## K8300.1 — lower order of discarded mixed representations on a fixed residual progression

Let X tend to infinity through real values. Define A_X={N integer:X<N<=2X, N=4 mod 12, N>=16}. This is a subset of H: N/2 is even >=8 and N-1 is divisible by 3 and >=15. For sufficiently large X, choose primes p and r,q with
X/2<p<=3X/4, p=5 mod 12;
5<=r<=X^(1/4);
X/(2r)<q<=3X/(4r), q=11*r^{-1} mod 12.
The inverse exists since r is prime >=5. Put b=rq, N=p+b. Then X<N<=3X/2<=2X and N=4 mod 12. Also q>r for X>4 since r^2<=sqrt X<X/2. For sufficiently large X, r^3<=X^(3/4)<=X-3<N-3, so b is discarded at the actual cube cutoff. Each triple (p,r,q) contributes a distinct (N,p) to the summed B count, because the least factor r of b=N-p is unique and q=b/r. There is no assumption of independence of primality at two fixed-sum positions.

The fixed-modulus PNT gives #p asymptotic to X/(16 log X) and #q >= c X/(r log X) for an absolute c>0 and all r in the range once X is sufficiently large. Indeed t=X/(2r)>=X^(3/4)/2 tends uniformly to infinity; the interval (t,3t/2] and the four reduced classes modulo 12 admit a common asymptotic relative bound, and log t<=log X. The rectangular count factors exactly as #p times the sum over r of #q. By the reciprocal-prime sum (Mertens, or partial summation of PNT), sum_{5<=r<=X^(1/4),prime}1/r is asymptotic to log log X. Hence
sum_{N in A_X} B(N) >> X^2 log log X/log^2 X.
This is an unconditional classical-input candidate deduction with complete independent analytical review pending. No explicit threshold, no pointwise lower bound for B and no claim about R.

## K8400.1 — matching aggregate upper order and normalization

For an upper bound ignore sum restrictions except p,b<=2X. Each discarded odd semiprime b has a unique factorization r*q, r<=q prime, r^3<=N-3<=2X. Hence
sum_{N in A_X} B(N) <= pi(2X)*sum_{3<=r<=(2X)^(1/3),prime} pi(2X/r)
<< X^2/log^2 X * sum_{r<=(2X)^(1/3),prime}1/r
<< X^2 log log X/log^2 X.
The uniform elementary PNT upper bound applies since 2X/r>=(2X)^(2/3). Therefore the two-sided order is established as a candidate application of known inputs.

For C(N) as above, expand its nonnegative divisor product: C(N)=C2 sum_{d|N} f(d), where f(d)=product_{ell|d}1/(ell-2) on odd squarefree d (f(1)=1), zero otherwise. Then sum_{N<=2X} C(N)<=2XC2 sum_d f(d)/d=O(X), since product_{ell>2}(1+1/(ell*(ell-2))) converges. Thus sum_{N in A_X} C(N)N/log^2 N=O(X^2/log^2 X). The ratio of sums implies, for all sufficiently large X,
max_{N in A_X} [B(N)/(C(N)N/log^2 N)] >> log log X.
All denominators positive; the maximum bound uses no assumption about distribution of the large ratio within A_X. In particular no fixed constant uniform eventual upper bound B(N)<=K C(N)N/log^2 N on H is possible if this candidate deduction passes independent analytical review. No assertion that this is true for every N or for the restricted Chen witness subset used in the proof of Li's theorem. No improved error for Goldbach exceptions. This result is independent of the earlier unreviewed moment and jump bounds.

## G8500.1 — transfer stop

From an unrestricted lower bound D(N)>=a C(N)N/log^2 N, substitution gives 2R+Q>=a C(N)N/log^2 N-B-epsilon_2. The preceding aggregate shows why merely subtracting all discarded B cannot give a uniform positive lower bound by a fixed smaller constant. It does NOT disprove Chen, Li's weighted sieve, or a stronger future bound on a carefully chosen subset of witnesses. It does not show 2R+Q=0 at any actual target. The artificial support test is separate: deletion of one endpoint of every distinct prime pair at a fixed N annihilates R; B and Q involve a prime and a composite and may change under arbitrary consistent prime-support deletion. Their upper bounds persist; no invariance of the full Chen lower bound for modified supports is claimed. An aggregate cannot exclude an isolated target with R=0. The proposed subtraction lacks genuinely new target-specific prime-pair input. Do not repeat this transfer, O221.1, O75.1 or O951.1 under new names. No further L4 attempt executed.

## C8600.1 — independent finite checks

All N=4 mod 12 in the disjoint intervals (1200,2400], (6000,12000], (24000,48000], 100/500/2000 targets. C++17 g++ 14.2.0 (-O3 -Wall -Wextra -Werror), exact trial division for Omega and least factors; Python 3.13.5 NumPy 2.3.5, Eratosthenes and unique sorted semiprime products, vector masks. All 2600 rows with eight integer fields match byte for byte. D, ordered PP, Q, B, epsilon_2, rectangle sums:
X=1200: 17303,6528,2315,8416,44,48;
X=6000: 307717,104624,41573,161343,177,1012;
X=24000: 3824838,1218248,561051,2044928,611,12555.
Each exact rectangle sum separately agrees with product-of-prime-counts calculation, and is <=B; all H memberships and decomposition identities pass. No asymptotic numerical fit or claim of new verification range. Single run 1.66s exit 0. Row SHA-256 aaf470e01b8676461167f9312ba51c4c87519ef8b6ed8e3b65bfe3239167ff0b. Reproduce python results/stages8001-9000/verify.py.
- reference.cpp blob 0532d95b555693ff8aded88d3b925fafcdeaa422, SHA-256 04d63477a32e731a5c7a21736f6116f67579c98aeb6b90dea563794df7dd0aea.
- verify.py blob 5f6068c6e19c8187905f76ab276a7bfa84222a6b, SHA-256 f3f7562531fd15e1f5b7719d2237b5c246cb570bb90abacfba65c47ab23870fa.
- Verification.log blob 7a3e7d5ba00e84b8ccad5151c3859cd2d5b9eaac, SHA-256 624de515f3203aed98e3f7086a9b435a40670357e3706a7b84c7d4c2433d29ba.
Remote exact text and blob hashes agree with local files. Finite checks do not certify K8300.1/K8400.1 as analytic theorems.

## A8700.1 — scope of verification

No local Lean, Sage or PARI executable available at inspection. No new formal CI or new complete independent analytic review. Historical 285 explicit audits (284 theorem audits, one definition) unchanged. All new analytic statements remain candidates and all previous review gates persist. No change to prior claims, no new manuscript or submission.

## G8800.1 / A8900.1 — scientific evaluation recommended now

The scoped affine transfer closed at G7900.1; the Chen subtraction transfer is now closed at G8500.1. Neither changes the first missing universal theorem. The 191–1000 external audit and later independent analytic validation remain pending. Applying the existing stop rules, recommend an early global scientific evaluation before further numbered direct blocks, despite the planned checkpoint 12000. This is a process/viability decision, NOT a new global impossibility theorem or a claim that the earlier conditional notification trigger has been satisfied mathematically. Existing reminder schedule not changed. Prioritize a dependency audit with independently documented verdicts for K216.1/K536.1/K936.1 and K5200.1–K6600.1 plus new K8300.1/K8400.1. Require an explicitly distinct prime-sensitive lower input before resuming L4; otherwise maintain stop and develop independently valid papers only with appropriate review. Do not fill the remaining numbered blocks merely to reach 12000.

## A9000.1 — grouped closure

8001–8100 novelty/review gate; 8101–8200 exact count bridge; 8201–8300 lower rectangle; 8301–8400 upper and arithmetic normalization; 8401–8500 scoped transfer stop; 8501–8600 finite exact suite; 8601–8700 certification scope (new Lean and external review NOT EXECUTED); 8701–8800 stop rule; 8801–8900 evaluation recommendation (full evaluation NOT EXECUTED); 8901–9000 append-only integration and closure. Ten dispositions, not 1000 individual completed stages. Next 9001–10000 NOT EXECUTED; first action recommended: scientific evaluation and independent review, not another speculative direct attack. O78.1/O75.1/O951.1 unchanged. Both conjectures remain open. No automatic main merge, publication, autonomous deployment or universal proof.
