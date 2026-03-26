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
import tools as t
import spice_tools as st
from animation_tools2 import plot_animated_orbits as ao

# plt.style.use('default')
plt.style.use('dark_background')
##################################################

figsize=(6.5,6.5)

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

n_per_frame=30

# colors=['#e55d87','#dc6bab','#c97dc9','#af8fe0','#91a0ed','#75aef1','#61baed','#5fc3e4']

colors=['C0','#E2DB1F','#DBBE3E','#D3A15D','#CC847C','#C4679C','#BD4ABB','#B52DDA','#AE10F9']

planet_colors=['lightgreen','lightblue']

if __name__=='__main__' :   

    # load mspiakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel_1.tm')      
        
    # propagated orbit
    names=['fb1x','bx','fb2x','cx','fb3x','dx','fb4x','ex','fb5x','fx','fb6x','gx','fb7x','hx']
    
    ephemeris=np.loadtxt('ax.csv',delimiter=',')
    op_rs=ephemeris[:,:3]
    times=ephemeris[:,-1]
    
    for name in names :
        ephemeris=np.loadtxt(name+'.csv',delimiter=',')
        data=ephemeris[:,:3]
        time=ephemeris[:,-1]    
        op_rs=np.concatenate((op_rs,data))
        times=np.concatenate((times,time))
        print(name)
        
    STEPS=len(op_rs)

    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,"ECLIPJ2000",OBSERVER)
    psp_rs=psp_states[:,:3]
        
    # plot orbits
    # t.plot_orbits([psp_rs,psp_rs1,psp_rs2,psp_rs3,psp_rs4,psp_rs5,psp_rs6,psp_rs7,psp_rs8],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Simulation',labels=['PSP','a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    t.plot_orbits([psp_rs,op_rs],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Simulation',labels=['PSP','a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    
    # plot distance
    t.plot_distance(_states=op_rs,_cb_states=psp_rs,_ts=times,days=True)
    
    # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)
    # t.plot_distance(op.rs[:STEPS,:],np.array(times)-times[0],_cb_states=psp_rs,show_plot=True,days=True,title=str(perts['A_srp']))
    