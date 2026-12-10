#!/usr/bin/env python3
"""Exact checks of the selected cyclic dephasing discriminator, not mixability proof."""
from fractions import Fraction as F
import json
from pathlib import Path

gamma,mu=F(1),F(3,10)
assert 3*mu**2<gamma**2  # exactly a,b>0, with sqrt(3) eliminated
upper=F(7,10)/(F(97,100)*3)
assert upper==F(70,291)<mu
# log2<.7 follows by the positive exponential series: exp(.7)>2.
x=F(7,10)
lower_exp=sum((x**j)/__import__('math').factorial(j) for j in range(5))
assert lower_exp>2
receipt={
 'scope':'Exact arithmetic for one CP-but-no-commuting-static instance; full sharp mixability theorem is a primary-source import.',
 'gamma':str(gamma),'mu':str(mu),'cp_slack_gamma2_minus_3mu2':str(gamma**2-3*mu**2),
 'alpha':str(F(1,100)),'certified_quantile_upper':str(upper),
 'exp_0_7_positive_series_lower':str(lower_exp),
 'bound_gap_mu_minus_upper':str(mu-upper),
 'external_elementary_import':'pi>3; sin(2x)=2sin(x)cos(x); standard Cauchy quantile bound',
 'not_checked':'No numerical or finite check proves existence/nonexistence for a general noncommuting quantum bath.'
}
path=Path(__file__).with_name('cyclic_complex_receipt.json')
path.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
