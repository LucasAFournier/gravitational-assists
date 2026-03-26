# -*- coding: utf-8 -*-
"""
Created on Wed May  6 00:52:16 2020

@author: lucas
"""

import numpy as np
import matplotlib.pyplot as plt
plt.style.use('dark_background')

from sys import path
path.append('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\python_tools')
from OrbitPropagatorCart import OrbitPropagator as OP

import planetary_data as pd

cb=pd.sun

if __name__ == '__main__':
    # initial conditions of orbit parameters
    r_mag=3*cb['radius'] # km
    v_mag=np.sqrt(cb['mu']/r_mag) # km / s
    
    # initial position and velocity vectors
    r0=[r_mag,r_mag*0.01,r_mag*-0.5]
    v0=[0,v_mag,v_mag*0.5]
    
    # timespan
    tspan=6*3600*24.0 # s (1 day)
    
    # timestep
    dt=100.0 # s

    op=OP(r0,v0,tspan,dt,cb=cb)
    op.propagate_orbit()
    op.plot_3d(show_plot=True)
