#!/usr/bin/env python3
"""Does lensing give a photon frequency back?  Two independent computations of the moving-lens shift, and the cosmological effect of the longer path.  2026-12-03.

WRITTEN BEFORE RUNNING.  Claim under test (Cody): a lensed photon is accelerated and regains some frequency lost to expansion.
  If TRUE as a general effect: exit/enter > 1 for lensed photons whatever the lens motion, and a longer path arrives LESS redshifted.
  If FALSE: static lens -> exactly 1 (T2 of 2026-10-20); moving lens -> sign follows the direction of motion (gain and loss, mean 0); longer path -> MORE redshift.
Computation A: integrate d ln E/dt = 2 dPhi/dt (weak field, from the geodesic equation for ds^2 = -(1+2Phi)dt^2 + (1-2Phi)dx^2) past a moving point mass.
Computation B (independent): bend a ray past the mass AT REST with an RK4 Schwarzschild geodesic, then Lorentz-boost the in and out directions to the frame where the mass moves.
G = c = 1 for A and B.  Inputs M/b and V are ASSIGNED (small, to stay in the weak field); nothing is chosen from the answer."""
import math
import numpy as np
from scipy.integrate import quad, solve_ivp

def A(M, b, V):                      # photon x = t, y = b; mass at (0, V t)
    def f(t):
        dx, dy = t, b - V * t
        return 2 * (-M * dy * V / (dx * dx + dy * dy) ** 1.5)      # 2 * partial Phi / partial t at the photon, Phi = -M/r
    L = 1e5 * b
    return sum(quad(f, a, c, limit=500, epsabs=0, epsrel=1e-11)[0] for a, c in ((-L, -10*b), (-10*b, 10*b), (10*b, L)))

def deflection(M, b):                # u'' + u = 3 M u^2, u(0)=0, u'(0)=1/b; the next u = 0 is at phi = pi + deflection
    hit = lambda p, s: s[0]; hit.terminal, hit.direction = True, -1
    r = solve_ivp(lambda p, s: (s[1], -s[0] + 3 * M * s[0] ** 2), (0, 10), (0.0, 1 / b), events=hit, rtol=1e-13, atol=1e-15)
    return r.t_events[0][0] - math.pi

def B(M, b, V):                      # rest frame: in along +x, out bent toward the mass (-y); frequency unchanged there
    a = deflection(M, b)
    n_in, n_out = np.array([1.0, 0.0]), np.array([math.cos(a), -math.sin(a)])
    v = np.array([0.0, V]); g = 1 / math.sqrt(1 - V * V)
    lab = lambda n: g * (1 + v @ n)  # E_lab = g (1 + v.n') E_rest
    return lab(n_out) / lab(n_in) - 1

print("moving lens: V > 0 = mass moving TOWARD the side the ray passes on")
print(f"{'M/b':>8} {'V/c':>8} {'A (field integral)':>20} {'B (bend + boost)':>20} {'-4MV/b':>14}")
for M, V in ((1e-4, 1e-3), (1e-4, -1e-3), (1e-5, 3e-3), (1e-5, -3e-3), (1e-4, 0.0)):
    print(f"{M:8.0e} {V:8.0e} {A(M, 1.0, V):20.8e} {B(M, 1.0, V):20.8e} {-4*M*V:14.4e}")

V = 3e-3; dirs = np.linspace(0, 2 * math.pi, 3600, endpoint=False)
print(f"\nmean over all transverse directions of motion: {np.mean([-4e-5 * V * math.cos(t) for t in dirs]):.2e}")

# size, in astrophysical numbers (ASSIGNED, order of magnitude of a cluster lens): deflection 30 arcsec, transverse speed 1000 km/s
alpha, v = 30 / 206265, 1000 / 299792.458
print(f"cluster (deflection 30\", 1000 km/s): |dnu/nu| = v*alpha = {v*alpha:.2e};  a z=1 photon has lost 0.5 of its frequency")
# two images of ONE emission event arriving dt apart: (1+z2)/(1+z1) = a(t+dt)/a(t) ~ 1 + H0 dt.   H0 = 70 km/s/Mpc ASSIGNED
H0 = 70 / 3.0856775814913673e19
for yr in (1, 10):
    print(f"longer path by {yr:2d} yr: EXTRA redshift (1+z2)/(1+z1) - 1 = +{H0*yr*365.25*86400:.2e}")
