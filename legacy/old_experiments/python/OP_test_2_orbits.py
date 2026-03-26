# -*- coding: utf-8 -*-
"""
Created on Wed May  6 02:42:31 2020

@author: lucas
"""

import numpy as np
from math import sqrt

# import personal tools
from sys import path
path.append('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\Algorithms')
import planetary_data as pd
import tools as t
from OrbitPropagator_2_orbits import OrbitPropagator as OP

# time parameters
tspan=3600*24*1.0 # s
dt=100.0 # s

if __name__ == '__main__':
    r_mag=pd.earth['radius']+400.0
    v_mag=sqrt(pd.earth['mu']/r_mag)
    r0=np.array([r_mag,0,0])
    v0=np.array([0,v_mag,0])
    
    r_mag=pd.earth['radius']+1000
    v_mag=sqrt(pd.earth['mu']/r_mag*1.5)
    r00=np.array([r_mag,0,0])
    v00=np.array([0,v_mag,0.3])
    
    op0=OP(r0,v0,tspan,dt)
    op00=OP(r00,v00,tspan,dt)
    
    op0.propagate_orbit()
    op00.propagate_orbit()
    
    t.plot_n_orbits([op0.rs,op00.rs],labels=['0','1'],show_plot=True)