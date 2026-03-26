# -*- coding: utf-8 -*-
"""
Created on Wed May  6 12:06:04 2020

@author: lucas
"""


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
    op0=OP(t.tle2coes('ISS_TLE.txt'),tspan,dt,coes=True,deg=False)
    
    # STARLINK_31
    op1=OP(t.tle2coes('STARLINK_31_TLE.txt'),tspan,dt,coes=True,deg=False)

        
    t.plot_n_orbits([op0.rs,op1.rs],labels=['ISS','STARLINK 31'],show_plot=True)
    
    
    