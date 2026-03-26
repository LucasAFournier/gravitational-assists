##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import math as m
#from scipy.integrate import ode
from mpl_toolkits.mplot3d import Axes3D
import spiceypy as spice
from matplotlib.animation import FuncAnimation

# import data
from sys import path
path.append('../python_tools')
import planetary_data as pd
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
import spice_tools as st
from animation_tools2 import plot_animated_orbits as ao

# psp ephemeris
import heliopy.data.spice as hspicedata
import heliopy.spice as hspice
from datetime import datetime, timedelta
# import astropy.units as u

plt.style.use('dark_background')
##################################################

figsize=(10,10)

# central body
cb=pd.sun

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# AU
AU=True

# date of launch
date_ref='2018-Aug-12 08:17:00.0000 TDB'

date0='2018-Oct-02 08:17:00.0000 TDB'
date1='2018-Oct-04 15:17:00.0000 TDB'

spice.furnsh('../data/spice_data/latest_leapseconds.tls')
spice_date_ref=spice.str2et(date_ref)
spice_date0=spice.str2et(date0)
spice_date1=spice.str2et(date1)

# total steps of ephemeris data
# STEPS=int(spice_date1-spice_date0)//(3600)+1
# ind0=int(spice_date0-spice_date_ref)//(3600)+1
STEPS=10000
n_per_frame=500

# perturbations
perts=null_perts()
perts['n_bodies']=[pd.venus]
mass=1000 # kg

if __name__=='__main__' :   
    
    kernels = hspicedata.get_kernel('psp')
    kernels += hspicedata.get_kernel('psp_pred')
    hspice.furnish(kernels)
    psp = hspice.Trajectory('SPP')
    starttime = datetime(2018, 8, 14)
    endtime = starttime + timedelta(days=365)
    times = []
    
    while starttime < endtime:
        times.append(starttime)
        starttime += timedelta(hours=6)
    
    psp.generate_positions(times, 'Sun', 'ECLIPJ2000')
    
    # create time array for ephemeris data for all bodies (assume all are the same)
    times=st.tc2array((spice_date0,spice_date1),STEPS)

    # ephemeris of PSP
    # psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,FRAME,OBSERVER)
    # psp_rs=psp_states[:,:3]
    
    # ephemeris of Venus
    # venus_states=st.get_ephemeris_data('VENUS BARYCENTER',times,FRAME,OBSERVER)
    
    # initial conditions
    # state0=psp_states[0].tolist()
    state0=[1.098379482595352E+08,-9.039879494353341E+06,-6.306745185065523E+06,-1.756389975597031E+01,2.531304496557022E+01,-7.630324989543134E-01]
    
    op=OP(state0,times[-1]-times[0],times[1]-times[0],coes=False,date0=date0,propagator='dopri5',perts=perts,mass0=mass)
    
    # plot distance to Venus
    # t.plot_distance(pd.psp['ephemeris'][:,:3],times,planet=pd.venus,hours=True)
    # t.plot_distance(psp_states[:,:3],times,planet=pd.venus,hours=True)
    # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)    
    
    # plot altitude
    # t.plot_alts(pd.psp['ephemeris'][:,:3],times-times[0],hours=True)
    # t.plot_alts(psp_states[:,:3],times-times[0],hours=True)
    
    # plot velocity
    # t.plot_velocity(psp_states,times,hours=True,show_plot=True)
    # t.plot_velocity(op.rs,times,hours=True,show_plot=True)
    
    # plot acceleration
    # t.plot_acceleration(psp_states[:,:3],times-times[0],hours=True,show_plot=True)
    # t.plot_acceleration(op.rs[:len(times),:],times-times[0],hours=True,show_plot=True)
    
    # pao=ao([psp_rs,op.rs[:len(times),:]],times,planets=[pd.earth,pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE','PSP Simulation'],fade=False,figsize=figsize,view_init=(90,90))
    
    # launch animation
    # ani=FuncAnimation(fig=pao.fig,func=ao.animation_update,frames=range(pao.n_steps),fargs=(pao,),interval=100)
    
    # save animation
    # ani.save('../data/gifs/PSP15.mp4',writer='imagemagick',fps=10,dpi=300)
    
    # plt.show()
