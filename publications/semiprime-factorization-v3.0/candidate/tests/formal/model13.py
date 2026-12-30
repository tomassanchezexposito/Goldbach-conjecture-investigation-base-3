import z3
I='(declare-const a Int)(declare-const b Int)(declare-const n Int)'
base=I+'(assert (and (> n 0) (< n 18446744073709551616) (<= 0 a) (< a n) (<= 0 b) (< b n)))'
expr='(ite (>= a (- n b)) (- a (- n b)) (+ a b))'
checks={
 'addmod_range':base+f'(assert (or (< {expr} 0) (>= {expr} n)))',
 'addmod_branch_no_overflow':base+'(assert (< a (- n b)))(assert (>= (+ a b) 18446744073709551616))',
 'addmod_branch_no_underflow':base+'(assert (>= a (- n b)))(assert (< (- a (- n b)) 0))',
 'addmod_congruence':base+f'(assert (not (= {expr} (mod (+ a b) n))))',
 'budget_increment': '(declare-const e Int)(declare-const cap Int)(assert (and (<= 0 e) (< e cap) (<= cap 200000)))(assert (or (> (+ e 1) cap) (>= (+ e 1) 18446744073709551616)))',
 'short_delta_bound': '(declare-const d Int)(declare-const h Int)(declare-const k2 Int)(assert (and (<= 0 d) (< d 8589934592) (<= 0 h) (<= h 270582939648) (<= 0 k2) (<= k2 3969)))(assert (>= (+ d (* 2 h) k2) 18446744073709551616))',
}
for name,s in checks.items():
    a=z3.Solver()
    a.set(timeout=10000)
    a.from_string(s)
    r=str(a.check())
    print(name,r,flush=True)
    assert r=='unsat',(name,r)
print('PASS',len(checks),'model obligations')
