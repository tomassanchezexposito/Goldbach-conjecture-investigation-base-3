"""Finite cross-check of Stage 1000 certificates using recurrence and Newton values.
No monomial arithmetic, Touchard moments, or prime-distribution inference.
"""
from fractions import Fraction as F
from math import comb, factorial


def charlier_values(x, a, d):
    c = [F(1)]
    if d:
        c.append(x-a)
    for j in range(1, d):
        c.append((x-a-j)*c[j]-a*j*c[j-1])
    return c


def poisson_expect(values, b):
    # Newton forward differences, E[binom(Z,j)] = b**j/j!.
    row = list(values)
    total = F(0)
    j = 0
    while row:
        total += row[0]*b**j/factorial(j)
        row = [v-u for u, v in zip(row, row[1:])]
        j += 1
    return total


def check(intensities, degrees):
    counts = dict(fixtures=0, widths=0, orthogonality=0, integer_brackets=0, shifts=0, means=0)
    for a in map(F, intensities):
        for d in degrees:
            K = sum(a**j/factorial(j) for j in range(d+1))
            c = [charlier_values(x,a,d) for x in range(65)]
            q = [sum((-1)**j*v[j]/factorial(j) for j in range(d+1))/K for v in c]
            assert q[0] == 1
            for x in range(64):
                assert q[x+1] == (-1)**d*c[x][d]/(factorial(d)*K)
                counts['shifts'] += 1
            for x in range(65):
                assert (1-x)*q[x]**2 <= int(x==0) <= q[x]**2
                counts['integer_brackets'] += 1
            assert poisson_expect([v*v for v in q[:2*d+1]],a) == 1/K
            counts['means'] += 1
            for j in range(d+1):
                assert poisson_expect([v[d]*v[j] for v in c[:d+j+1]],a) == (factorial(d)*a**d if j==d else 0)
                counts['orthogonality'] += 1
            for b in (a,a+F(1,2),a+1):
                rhs = b*sum(comb(d,i)**2*factorial(i)*b**i*(b-a)**(2*(d-i)) for i in range(d+1))/(factorial(d)**2*K*K)
                assert poisson_expect([x*q[x]**2 for x in range(2*d+2)],b) == rhs
                counts['widths'] += 1
            counts['fixtures'] += 1
    return counts


if __name__ == '__main__':
    print('historical_grid', check((1,2,4,8,16),range(9)))
    print('additional_grid', check((F(1,3),F(5,2),F(17,2),32),range(9,13)))
    print('PASS: recurrence and Newton factorial-moment cross-check; finite only')
