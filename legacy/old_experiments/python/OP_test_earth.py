# -*- coding: utf-8 -*-
"""
Created on Wed May  6 00:52:16 2020

@author: lucas
"""

import numpy as np
import matplotlib.pyplot as plt
plt.style.use('dark_background')

from sys import path
path.append('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\Algorithms')
from OrbitPropagatorCart import OrbitPropagator as OP

import planetary_data as pd

cb=pd.earth

if __name__ == '__main__':
    # initial conditions of orbit parameters
    r_mag=cb['radius']+1500.0 # km
    v_mag=np.sqrt(cb['mu']/r_mag) # km / s
    
    # initial position and velocity vectors
    r0=[r_mag,r_mag*0.01,r_mag*-0.01]
    v0=[0,v_mag,v_mag*0.3]
    
    # timespan
    tspan=100*60.0 # s
    
    # timestep
    dt=100.0 # s
    
    op=OP(r0,v0,tspan,dt)
    op.propagate_orbit()
    op.plot_3d(show_plot=True)
