##################################################
# import package
#import numpy as np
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
#from OrbitPropagator import OrbitPropagator as OP
#from OrbitPropagator import null_perts
import tools as t
import spice_tools as st

plt.style.use('dark_background')
##################################################

# central body
cb=pd.sun

# total steps of ephemeris data
STEPS=10000

# reference frame of data
FRAME='ECLIPJ2000'

# observer of planetary bodies
OBSERVER='SUN'


if __name__ == '__main__':
    
    # load metakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/Halley_0_kernel.tm')
    
    # get data from ephemeris file
    ids,names,tcs_sec,tcs_cas=st.get_objects(['../data/spice_data/de432s.bsp','../data/spice_data/2688_Halley_0.spk'],display=True,keywords=['EARTH B','MARS B','JUPITER B','HALLEY'])
    
    # create empty list for all ephemeris data
    rs=[]
    
    # for each body in solar system
    for i in range(len(names)):
        # create custom time array for ephemeris data for each body (assume different)
        times=st.tc2array(tcs_sec[i],STEPS)
        
        # add ephemeris data to list
        rs.append(st.get_ephemeris_data(names[i],times,FRAME,OBSERVER))
        
    # calculate times, states and COEs for PSP
    psp_ts_array=st.tc2array(tcs_sec[-1],STEPS)
    psp_ts_list=st.tc2list(tcs_sec[-1],STEPS)
    psp_states=st.get_ephemeris_data(names[-1],psp_ts_array,FRAME,OBSERVER)
    psp_coes=t.calculate_coes(psp_states,mu=cb['mu'],print_results=False)

    # plot apoaspe/periapse, altitude and COEs
    #t.plot_apoapse_periapse(psp_coes,psp_ts_list,show_plot=True,days=True,AU=True)
    #t.plot_alts(psp_states,psp_ts_list,days=True,show_plot=True,AU=True)
    t.plot_coes(psp_coes,psp_ts_list,days=True,show_plot=True,rel=False,AU=True)
    
    # plot orbits   
    #t.plot_orbits(rs,names,show_plot=True,AU=True,cb=pd.sun,figsize=(20,10),title='PSP Trajectory in the Solar System',show_axes=False)