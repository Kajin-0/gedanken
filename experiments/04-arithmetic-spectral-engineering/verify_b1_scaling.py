"""Scalar normalized Lorentzian water-fill regression; not a Maxwell solver."""
import math
from scipy.integrate import quad

for gamma in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10):
    L = (3 * gamma**2 / 4)**(1/3)
    assert L < .5
    p = 2 * L**3/gamma**2 * quad(lambda t: 1-t*t, 0, 1)[0]
    c = 4*(L-gamma*math.atan(L/gamma))/math.log(2)
    # Integrate in scaled detuning t=x/L, retaining the exact central width.
    a = gamma/L
    q = 2*L/math.log(2)*quad(lambda t: math.log1p((1-t*t)/(t*t+a*a)), 0, 1, epsabs=1e-11)[0]
    assert abs(p-1)<1e-12 and abs(q/c-1)<1e-8
    print(f'{gamma:.0e}  L={L:.10g}  C={c:.10g}  C/gamma^(2/3)={c/gamma**(2/3):.9f}')
print(f'limit={4*(3/4)**(1/3)/math.log(2):.9f}')
