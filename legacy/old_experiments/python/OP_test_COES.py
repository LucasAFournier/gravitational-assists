# -*- coding: utf-8 -*-
"""
Created on Wed May  6 10:33:32 2020

@author: lucas
"""

from sys import path
path.append('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\Algorithms')
from OrbitPropagator import OrbitPropagator as OP
import tools as t
import planetary_data as pd

# central body
cb=pd.earth

# time parameters
tspan=3600*24*1.0
dt=10.0

if __name__ == '__main__':
    #a,e,i,ta,aop,raan=coes
    
    # ISS
    c0=[cb['radius']+414.0,0.0006189,51.6393,0.0,234.1955,105.6372]
    
    # GEO
    c1=[cb['radius']+35800,0.0,0.0,0.0,0.0,0.0]
    
    # random
    c2=[cb['radius']+3000,0.3,20.0,0.0,15.0,40.0]
    
    
    # create orbit propagatior instances
    op0=OP(c0,tspan,dt,coes=True)
    op1=OP(c1,tspan,dt,coes=True)
    op2=OP(c2,tspan,dt,coes=True)
   
    t.plot_orbits([op0.rs,op1.rs,op2.rs],labels=['ISS','GEO','Random'],show_plot=True)
    
    
    