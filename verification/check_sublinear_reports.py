"""No dependencies. Evaluate the shell bound and one explicit converse exponent."""
from math import log, log2, sqrt


def h(x):
    if x in (0,1):
        return 0.
    return -x*log2(x)-(1-x)*log2(1-x)


def inv(y):
    l,r = 0.,.5
    for _ in range(70):
        m = (l+r)/2
        if h(m) < y:
            l = m
        else:
            r = m
    return r


def F(c):
    return 1-h(.1+.8*inv(1-c))


q = 1+1.e-6
alpha = (q-1)/q
r = sqrt(alpha)
time = -log(.8)
# This quantity excludes the finite 1/n from the dyadic bins.
upper = F(.51) + q-1 + h(r) + time*alpha*(1+1/r)/log(2)
print(f'capacity={F(.5):.14f}  tilted upper={upper:.12f}')
assert abs(F(.5)-.30268413473047) < 1.e-13 and upper < .33
for R in (.40,.48):
    shell = (R-2*inv(R)*log2(.8)-.5)/2
    explicit = min(.01,alpha*(R-upper))
    print(f'R={R:.2f}  shell={shell:.10f}  explicit={explicit:.10g}')
    assert (shell>0) == (R == .48) and explicit > 7.e-8
