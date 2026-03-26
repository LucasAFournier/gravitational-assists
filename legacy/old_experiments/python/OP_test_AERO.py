##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
import math as m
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
tspan=3600*24*3 # days
dt=100.0

# central body
cb=pd.earth

if __name__=='__main__':
    # define perturbations dictionary
    perts=null_perts()
    perts['aero']=True
    perts['Cd']=5.2
    perts['A']=(1e-3)**2/4.0 # km^2
    
    # initial mass of spacecraft
    mass0=10.0 # kg
    
    # perigee and apogee
    rp=215+cb['radius'] # km
    ra=300+cb['radius'] # km
    
    # orbital parameters
    a=(rp+ra)/2.0 # km
    e=(ra-rp)/(ra+rp)
    i=65.2
    ta=332.0
    aop=58.0
    raan=340.0
    
    # calculate initial state vector
    state0=[a,e,i,ta,aop,raan]
    
    op=OP(state0,tspan,dt,coes=True,mass0=mass0,perts=perts)
    op.plot_alts(show_plot=True,hours=True)
    op.plot_orbit(show_plot=True)
    op.calculate_coes()
    op.plot_coes(show_plot=True,hours=True)
    op.calculate_apoapse_periapse()
    op.plot_apoapse_periapse(show_plot=True,hours=True)