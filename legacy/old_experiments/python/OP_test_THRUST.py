##################################################
# import package
import numpy as np
#import matplotlib.pyplot as plt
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
#import tools as t
#import spice_tools as st

#plt.style.use('dark_background')
##################################################

# time parameters
tspan=3600*10 # hours
dt=100.0

# central body
cb=pd.earth

if __name__=='__main__':
    # define perturbations dictionary
    perts=null_perts()
    perts['thrust']=0.327
    perts['isp']=4300
    perts['thrust_direction']=-1
    
    # initial mass of spacecraft
    mass0=50.0 # kg
    
    # calculate initial state vector
    state0=[cb['radius']+800,0.01,10.0,0.0,0.0,0.0]
    
    op=OP(state0,tspan,dt,deg=True,coes=True,mass0=mass0,perts=perts)
    op.plot_alts(show_plot=True,hours=True)
    op.plot_orbit(show_plot=True)
    op.calculate_coes()
    op.plot_coes(show_plot=True,hours=True)
    op.calculate_apoapse_periapse()
    op.plot_apoapse_periapse(show_plot=True,hours=True)