##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
import math as m
#from scipy.integrate import ode
import spiceypy as spice

import spice_tools as st
import velocity_space_plot as vsp
import planetary_data as pd
import tools as t

plt.style.use('default')
##################################################

AU2km=1.4959787e8 # AU to km

figsize=(10,10)

# specific impulse km.s-1
u1=3.48  # Merlin Vacuum 1D
u2=3.8 # Raptor Vacuum engine
u3=3.43 # Rutherford Vacuum (Rocketlab)
u4=3.206 # RD-108A (Soyouz)


v0=29.8 # km.s-1

xs=np.linspace(0,1,500)

ys1=[np.exp(x*v0/u1)-1 for x in xs]

ys2=[np.exp(x*v0/u2)-1 for x in xs]

ys3=[np.exp(x*v0/u3)-1 for x in xs]

ys4=[np.exp(x*v0/u4)-1 for x in xs]


plt.yscale('log')

plt.plot(xs,ys1)

plt.plot(xs,ys2)

plt.plot(xs,ys3)

plt.plot(xs,ys4)