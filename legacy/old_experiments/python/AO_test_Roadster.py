##################################################
# import package
#import numpy as np
import matplotlib.pyplot as plt
#import datetime
#import math as m
#from scipy.integrate import ode
from mpl_toolkits.mplot3d import Axes3D
import spiceypy as spice
from matplotlib.animation import FuncAnimation

# import data
from sys import path
path.append('../python_tools')
import planetary_data as pd
#from OrbitPropagator import OrbitPropagator as OP
#from OrbitPropagator import null_perts
#import tools as t
import spice_tools as st
from animation_tools import plot_animated_orbits as ao

plt.style.use('dark_background')
##################################################

figsize=(10,10)

# central body
cb=pd.sun

# total steps of ephemeris data
STEPS=100000
t_per_frame=200

# reference frame of data
FRAME='ECLIPJ2000'

# observer of planetary bodies
OBSERVER='SUN'

# AU
AU=True

# load metakernel for solar system ephemeris
spice.furnsh(['../data/spice_data/SpaceX_Roadster_0_kernel.tm','../data/spice_data/psp_0_kernel.tm'])

# get data from ephemeris file
ids,names,tcs_sec,tcs_cas=st.get_objects(['../data/spice_data/SpaceX_Roadster_0.spk','../data/spice_data/de432s.bsp','../data/spice_data/Parker_Solar_Probe_0.spk'],keywords=['EARTH B','MARS B','SOLAR'],display=True)

# create empty list for all ephemeris data
rs_list=[]

# for each body in solar system

for i in range(len(names)):
    # create custom time array for ephemeris data for each body (assume different)
    times=st.tc2array(tcs_sec[i],STEPS)
    
    # find smallest time 
    # add ephemeris data to list
    rs_list.append(st.get_ephemeris_data(names[i],times,FRAME,OBSERVER))

pao=ao(rs_list,times,t_per_frame=100,cb=cb,labels=names,fade=True,figsize=(16,8))

# launch animation
ani=FuncAnimation(fig=pao.fig,func=ao.animation_update,frames=range(pao.n_steps),fargs=(pao,),interval=100)

# save animation
#ani.save('../data/TSLA.gif',writer='imagemagick',fps=10,dpi=300)

plt.show()
