##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
#import math as m
#from scipy.integrate import ode
#from mpl_toolkits.mplot3d import Axes3D
import spiceypy as spice

# import data
from sys import path
path.append('../python_tools')
import planetary_data as pd
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
import spice_tools as st

plt.style.use('dark_background')
##################################################

# central body
cb=pd.earth

# total steps of ephemeris data
STEPS=100000

# reference frame of data
FRAME='ECLIPJ2000'

# observer of planetary bodies
OBSERVER='SUN'


if __name__ == '__main__':
    
    # load metakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/solar_system_kernel.tm')
    
    # get data from ephemeris file
    ids,names,tcs_sec,tcs_cas=st.get_objects(['../data/spice_data/de432s.bsp'],display=True,criteria=['BARYCENTER'])
    
    # create time array for ephemeris data for all bodies (assume all are the same)
    times=st.tc2array(tcs_sec[0],STEPS)
    
    # create empty list for all ephemeris data
    rs=[]
    
    # for each body in solar system
    for name in names:
        # add ephemeris data to list
        rs.append(st.get_ephemeris_data(name,times,FRAME,OBSERVER))
        
    t.plot_orbits(rs,names,show_plot=True,AU=True,cb=pd.sun,figsize=(20,10),title='Solar System',show_axes=False)