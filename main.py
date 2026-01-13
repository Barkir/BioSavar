import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad, quad_vec
import plotly.graph_objects as go
import IPython.display as HTML
import sympy as smp
from sympy.vector import cross

import wires


# t is a vector
phi = np.linspace(0, 2*np.pi, 500)


t, x, y, z = smp.symbols("t x y z")
lx, ly, lz = wires.cissoid_numpy(phi)
l_vec = wires.cissoid_expr

# PLOT PART
################################################
#
# plt.figure(figsize=(7, 7))
# plt.plot(lx, ly)
# plt.xlabel("$x$")
# plt.ylabel("$y$")
# plt.show()

################################################
################################################
# Solving integral
r = smp.Matrix([x, y, z])
sep = r-l_vec

integral = smp.diff(l_vec, t).cross(sep) / sep.norm()**3

dBxdt = smp.lambdify([t, x, y, z], integral[0])
dBydt = smp.lambdify([t, x, y, z], integral[1])
dBzdt = smp.lambdify([t, x, y, z], integral[2])

def B(x, y, z):
    return np.array([quad_vec(dBxdt, 0, 2*np.pi, args=(x, y, z))[0],
                     quad_vec(dBydt, 0, 2*np.pi, args=(x, y, z))[0],
                     quad_vec(dBzdt, 0, 2*np.pi, args=(x, y, z))[0],
        ])

argument = np.linspace(-5, 5, 20)
xv, yv, zv = np.meshgrid(argument, argument, argument)
B_field = B(xv, yv, zv)
Bx, By, Bz = B_field

Bx[Bx>20] = 20
By[By>20] = 20
Bz[Bz>20] = 20

Bx[Bx<-20] = -20
By[By<-20] = -20
Bz[Bz<-20] = -20


####################################
# Plotly
####################################

data = go.Cone(x=xv.ravel(), y=yv.ravel(), z=zv.ravel(),
               u=Bx.ravel(), v=By.ravel(), w=Bz.ravel(),
               colorscale='Inferno', colorbar=dict(title='$x^2$'),
               sizemode="absolute", sizeref=20)

layout = go.Layout(title=r'Plot Title',
                   scene=dict(xaxis_title=r'x',
                              yaxis_title=r'y',
                              zaxis_title=r'z',
                              aspectratio=dict(x=1, y=1, z=1),
                              camera_eye=dict(x=1.2, y=1.2, z=1.2)))

fig = go.Figure(data=data, layout=layout)
fig.add_scatter3d(x=lx, y=ly, z=lz, mode='lines',
                  line=dict(color='green', width=10))


fig.show()
