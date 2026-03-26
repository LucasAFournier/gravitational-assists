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
cb=pd.sun

# total steps of ephemeris data
STEPS=100000

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'


if __name__ == '__main__':
    
    # load metakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel.tm')
    
    # get data from ephemeris file
    ids,names,tcs_sec,tcs_cas=st.get_objects(['../data/spice_data/Parker_Solar_Probe_0.spk'],display=True,keywords=['SOLAR'])

    # times array        
    times=st.tc2array(tcs_sec[0],STEPS)
    
    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,FRAME,OBSERVER)
    psp_rs=psp_states[:,:3]
    
    # calculate times, states and COEs for PSP
    psp_ts_list=st.tc2list(tcs_sec[-1],STEPS)
    psp_coes=t.calculate_coes(psp_states,mu=pd.sun['mu'])
    
    # plot apoaspe/periapse, altitude and COEs
    #t.plot_apoapse_periapse(psp_coes,psp_ts_list,show_plot=True,days=True,AU=False)
    #t.plot_alts(psp_states,times,days=True,AU=True,show_plot=True)
    #t.plot_coes(psp_coes,psp_ts_list,days=True,AU=True,show_plot=True,rel=False)
    #t.plot_velocity_space(psp_states,show_plot=True,mu=cb['mu'],AU=False)
    #t.plot_energy(psp_states,show_plot=True,AU=False)
    #t.plot_energy_time(psp_states,show_plot=True,AU=False)
    #t.plot_distance(psp_states,earth_states,psp_ts_list,cb=pd.earth,show_plot=True,days=True,AU=True)
    
    # plot orbits   
    # t.plot_orbits([psp_rs],planets=[pd.mercury,pd.venus,pd.earth],tcs=tcs_sec[0],steps=STEPS,labels=['SOLAR PROBE PLUS'],show_plot=True,AU=True,title='PSP Trajectory in the Solar System')