"""Exact rational check of the finite Choi rare-reference certificate."""
from fractions import Fraction as F
import json

x = F(1, 14000)  # r * half-trace error
Y = F(1, 2000000)  # r * nonvacuum reference probability
h = F(1, 100)  # t^2
# Upper bounds for square roots. All checked by exact squaring.
bounds = [(F(101, 10**6), Y*(2*h+x)),
          (F(85, 10**4), x),
          (F(71, 10**5), Y),
          (F(1001, 10**6), Y*(2+x))]
for upper, radicand in bounds:
    assert upper >= 0 and upper**2 >= radicand
# e^h <= 1/(1-h) < 51/50; e < 3 by its factorial series.
assert 1/(1-h) < F(51, 50)
a,b,c,d = [v[0] for v in bounds]
first = 21 * F(51, 50)/h * (2*x+2*a+Y)
vac = 21/h * (b+c)**2
last = 21*h*3*(x+2*d+Y)
score = first+vac+last
# Exact target score <= -9/4+42*h*3 = -99/100, for r>=2.
gap = F(9,4)-42*h*3
assert gap == F(99,100)
assert score < gap
print(json.dumps({"checks":7,"sqrt_majorants":4,"x_threshold":str(x),"y_threshold":str(Y),
                  "first":str(first),"vacuum":str(vac),"last":str(last),
                  "score_upper":str(score),"score_upper_decimal":float(score),
                  "target_gap_lower":str(gap),"strict_margin":str(gap-score),
                  "strict_margin_decimal":float(gap-score),"status":"PASS"},indent=2))
