##################################################
# import package
import numpy as np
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
from OrbitPropagator4 import OrbitPropagator as OP
from OrbitPropagator4 import null_perts
import tools2 as t
import spice_tools as st
from animation_tools2 import plot_animated_orbits as ao

# plt.style.use('default')
plt.style.use('default')
##################################################

figsize=(5,2.5)

# central body
cb=pd.sun

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# date of launch
# date_ref='2018-Aug-12 08:17:00.0000 TDB'

date0='2018-Aug-15 00:00:00.0000 TDB'
date1='2025-Jan-01 00:00:00.0000 TDB'


spice.furnsh('../data/spice_data/latest_leapseconds.tls')

spice_date0=spice.str2et(date0)
spice_date1=spice.str2et(date1)

STEPS=50000

times=st.tc2array((spice_date0,spice_date1),STEPS)

if __name__=='__main__' :

    # load mspiakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel_1.tm')      
        
    # create time array for ephemeris data for all bodies (assume all are the same)

    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,"ECLIPJ2000",OBSERVER)
    psp_rs=psp_states[:,:3]
    
    # op=np.loadtxt('a.csv',delimiter=',')[:,:3]
    
    # for name in names :
    #     data=np.loadtxt(name+'.csv',delimiter=',')[:,:3]        
    #     op=np.concatenate((op,data))
    
    # plot COEs
    psp_coes=t.calculate_coes(psp_states)
    t.plot_coes(psp_coes,times-times[0],save_plot=False,title='Parametres orbitaux',figsize=figsize,show_plot=False,days=True,rel=False,AU=True)
    
