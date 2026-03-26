import numpy as np
from sys import path
path.append('..\python_tools')
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
import planetary_data as pd

# time parameters
tspan=3600*24*2
dt=10.0

# central body
cb=pd.earth

if __name__ == '__main__':
    # define perts
    perts=null_perts()
    perts['J2']=True
    
    # ISS
    state0=t.tle2coes('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\python_tools\\ISS_TLE.txt')
    
    # book example
    #r0=np.array([-2384.46,5729.01,3050.46])
    #v0=np.array([-7.36138,-2.98997,1.64354])
    #state0=np.array(t.rv2coes(r0,v0))    
    
    # no raan shift example
    #state0=np.array([cb['radius']+600,0.1,90.01,0.0,0.0,0.0])
    
    # no aop shift example
    #state0=np.array([cb['radius']+600,0.1,63.435,0.0,0.0,0.0])
    
    op=OP(state0,tspan,dt,coes=True,deg=True,perts=perts)
    op.plot_orbit(show_plot=True)
    
    op.calculate_coes(deg=True)
    op.plot_coes(show_plot=True,hours=True)