##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
#import math as m
#from scipy.integrate import ode
#from mpl_toolkits.mplot3d import Axes3D
#import spiceypy as spice

# import data
from sys import path
path.append('..\python_tools')
import planetary_data as pd
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
#import spice_tools as st

#plt.style.use('dark_background')
##################################################

# time parameters
tspan=3600*24*100.0 # days
dt=500

# central body
cb=pd.earth

date0='2020-02-23'

if __name__=='__main__':
    # initial conditions
    iss_coes=t.tle2coes('../python_tools/ISS_TLE.txt')
    state0=[7164.0,0.001,0.0,0.0,0.0,0.0]
    
    # perturbations dictionary
    perts=null_perts()
    #perts['n_bodies']=[pd.moon]
    
    #op0=OP(state0,tspan,dt,coes=True,deg=True,perts=perts,date0=date0,propagator='dopri5')
    #op_ISS=OP(iss_coes,tspan,1000,coes=True,deg=True,perts=perts,date0=date0,propagator='dopri5')
    op0=OP(state0,tspan,1000,coes=True,deg=True,propagator='dopri5')
    
    #op0.calculate_coes()
    #op0.plot_coes(days=True,show_plot=True)
    
    #op_ISS.calculate_coes()
    #op_ISS.plot_coes(days=True,show_plot=True)
    
    #t.plot_orbits([op0.rs,op_ISS.rs,op0.perts['n_bodies'][0]['states'][:,:3]],labels=['ISS','GEO','Moon'],show_plot=True)
    