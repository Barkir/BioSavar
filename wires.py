import numpy as np
import sympy as smp

phi_sym = smp.symbols('t')


def flower_numpy(phi):
    return (1 + 3/4 * np.sin(3 * phi)) * np.array([np.cos(phi), np.sin(phi), np.zeros(len(phi))])
flower_expr = (1 + (3/4) * smp.sin(3*phi_sym))*smp.Matrix([smp.cos(phi_sym), smp.sin(phi_sym), 0])


def circle_numpy(phi):
    return np.array([np.cos(phi), np.sin(phi), np.zeros(len(phi))])
circle_expr = smp.Matrix([smp.cos(phi_sym), smp.sin(phi_sym), 0])

def helix_numpy(phi, a=1, b=0.3):
    return np.array([a*np.cos(phi), a*np.sin(phi), b*phi])
a=1
b=0.3
helix_expr = smp.Matrix([a*smp.cos(phi_sym), a*smp.sin(phi_sym), b*phi_sym])

def torus_knot_numpy(phi, p=2, q=3, R=2, r=0.5):
    return np.array([
        (R + r*np.cos(q*phi)) * np.cos(p*phi),
        (R + r*np.cos(q*phi)) * np.sin(p*phi),
        r*np.sin(q*phi)
    ])

p=2
q=3
R=2
r=0.5
torus_knot_expr = smp.Matrix([
    (R + r*smp.cos(q*phi_sym)) * smp.cos(p*phi_sym),
    (R + r*smp.cos(q*phi_sym)) * smp.sin(p*phi_sym),
    r*smp.sin(q*phi_sym)
])


def lemniscate_numpy(phi):
    scale = np.sqrt(np.cos(2*phi)**2 + 1e-8)
    return np.array([
        np.cos(phi) * scale,
        np.sin(phi) * scale,
        0.1*np.sin(2*phi)
    ])

lemniscate_expr = smp.Matrix([
    smp.cos(phi_sym) * smp.sqrt(smp.cos(2*phi_sym)**2 + 1e-8),
    smp.sin(phi_sym) * smp.sqrt(smp.cos(2*phi_sym)**2 + 1e-8),
    0.1*smp.sin(2*phi_sym)
])

def viviani_numpy(phi, R=2):
    return np.array([
        R*(1 + np.cos(phi)),
        R*np.sin(phi),
        2*R*np.sin(phi/2)
    ])

viviani_expr = smp.Matrix([
    R*(1 + smp.cos(phi_sym)),
    R*smp.sin(phi_sym),
    2*R*smp.sin(phi_sym/2)
])

def conical_spiral_numpy(phi, a=0.2, b=0.1, c=0.3):
    return np.array([
        a*phi*np.cos(b*phi),
        a*phi*np.sin(b*phi),
        c*phi
    ])

a=0.2
b=0.1
c=0.3
conical_spiral_expr = smp.Matrix([
    a*phi_sym*smp.cos(b*phi_sym),
    a*phi_sym*smp.sin(b*phi_sym),
    c*phi_sym
])

def sinusoidal_spiral_numpy(phi, n=4):
    r = np.cos(phi/n)**n
    return np.array([
        r*np.cos(phi),
        r*np.sin(phi),
        0.1*np.sin(4*phi)
    ])
n=4
sinusoidal_spiral_expr = smp.Matrix([
    smp.cos(phi_sym/n)**n * smp.cos(phi_sym),
    smp.cos(phi_sym/n)**n * smp.sin(phi_sym),
    0.1*smp.sin(4*phi_sym)
])

def epitrochoid_numpy(phi, R=5, r=3, d=5):
    return np.array([
        (R+r)*np.cos(phi) - d*np.cos((R+r)/r*phi),
        (R+r)*np.sin(phi) - d*np.sin((R+r)/r*phi),
        phi*0
    ])
R=5
r=3
d=5
epitrochoid_expr = smp.Matrix([
    (R+r)*smp.cos(phi_sym) - d*smp.cos((R+r)/r*phi_sym),
    (R+r)*smp.sin(phi_sym) - d*smp.sin((R+r)/r*phi_sym),
    0
])

def agnesi_numpy(phi, a=2):
    t = np.tan(phi/2)
    return np.array([
        2*a*t,
        2*a/(1+t**2),
        0.1*np.sin(3*phi)
    ])
a=2
agnesi_expr = smp.Matrix([
    2*a*smp.tan(phi_sym/2),
    2*a/(1+smp.tan(phi_sym/2)**2),
    0.1*smp.sin(3*phi_sym)
])

def cissoid_numpy(phi, a=2):
    t = np.tan(phi)
    return np.array([
        a*t**2/(1+t**2),
        a*t**3/(1+t**2),
        phi*0
    ])
a=2
cissoid_expr = smp.Matrix([
    a*smp.tan(phi_sym)**2/(1+smp.tan(phi_sym)**2),
    a*smp.tan(phi_sym)**3/(1+smp.tan(phi_sym)**2),
    0
])
