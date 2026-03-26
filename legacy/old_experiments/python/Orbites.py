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

figsize=(10,10)

# central body
cb=pd.sun

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# date of launch
# date_ref='2018-Aug-12 08:17:00.0000 TDB'

date0='2018-Aug-15 00:00:00.0000 TDB'
date1='2018-Oct-03 08:00:00.0000 TDB'
date2='2019-Dec-26 18:00:00.0000 TDB'
date3='2020-Jul-11 03:00:00.0000 TDB'
date4='2021-Feb-20 20:00:00.0000 TDB'
date5='2021-Oct-16 09:00:00.0000 TDB'
date6='2023-Aug-21 11:00:00.0000 TDB'
date7='2024-Nov-06 18:00:00.0000 TDB'
date8='2025-Jan-01 00:00:00.0000 TDB'


spice.furnsh('../data/spice_data/latest_leapseconds.tls')

spice_date0=spice.str2et(date0)
spice_date1=spice.str2et(date1)
spice_date2=spice.str2et(date2)
spice_date3=spice.str2et(date3)
spice_date4=spice.str2et(date4)
spice_date5=spice.str2et(date5)
spice_date6=spice.str2et(date6)
spice_date7=spice.str2et(date7)
spice_date8=spice.str2et(date8)

STEPS1=int((spice_date1-spice_date0)/(3600))+1
STEPS2=int((spice_date2-spice_date1)/(3600))+1
STEPS3=int((spice_date3-spice_date2)/(3600))+1
STEPS4=int((spice_date4-spice_date3)/(3600))+1
STEPS5=int((spice_date5-spice_date4)/(3600))+1
STEPS6=int((spice_date6-spice_date5)/(3600))+1
STEPS7=int((spice_date7-spice_date6)/(3600))+1
STEPS8=int((spice_date8-spice_date7)/(3600))+1

times1=st.tc2array((spice_date0,spice_date1),STEPS1)
times2=st.tc2array((spice_date1,spice_date2),STEPS2)
times3=st.tc2array((spice_date2,spice_date3),STEPS3)
times4=st.tc2array((spice_date3,spice_date4),STEPS4)
times5=st.tc2array((spice_date4,spice_date5),STEPS5)
times6=st.tc2array((spice_date5,spice_date6),STEPS6)
times7=st.tc2array((spice_date6,spice_date7),STEPS7)
times8=st.tc2array((spice_date7,spice_date8),STEPS8)

STEPS=55952
times=st.tc2array((spice_date0,spice_date8),STEPS)

# colors=['#e55d87','#dc6bab','#c97dc9','#af8fe0','#91a0ed','#75aef1','#61baed','#5fc3e4']

colors=['#E2DB1F','#DBBE3E','#D3A15D','#CC847C','#C4679C','#BD4ABB','#B52DDA','#AE10F9']

planet_colors=['lightgreen','lightblue']

if __name__=='__main__' :   

    # load mspiakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel_1.tm')      
        
    # create time array for ephemeris data for all bodies (assume all are the same)

    # ephemeris of PSP
    psp_states1=st.get_ephemeris_data('SOLAR PROBE PLUS',times1,"ECLIPJ2000",OBSERVER)
    psp_rs1=psp_states1[:,:3]
    psp_states2=st.get_ephemeris_data('SOLAR PROBE PLUS',times2,"ECLIPJ2000",OBSERVER)
    psp_rs2=psp_states2[:,:3]
    psp_states3=st.get_ephemeris_data('SOLAR PROBE PLUS',times3,"ECLIPJ2000",OBSERVER)
    psp_rs3=psp_states3[:,:3]
    psp_states4=st.get_ephemeris_data('SOLAR PROBE PLUS',times4,"ECLIPJ2000",OBSERVER)
    psp_rs4=psp_states4[:,:3]
    psp_states5=st.get_ephemeris_data('SOLAR PROBE PLUS',times5,"ECLIPJ2000",OBSERVER)
    psp_rs5=psp_states5[:,:3]
    psp_states6=st.get_ephemeris_data('SOLAR PROBE PLUS',times6,"ECLIPJ2000",OBSERVER)
    psp_rs6=psp_states6[:,:3]
    psp_states7=st.get_ephemeris_data('SOLAR PROBE PLUS',times7,"ECLIPJ2000",OBSERVER)
    psp_rs7=psp_states7[:,:3]
    psp_states8=st.get_ephemeris_data('SOLAR PROBE PLUS',times8,"ECLIPJ2000",OBSERVER)
    psp_rs8=psp_states8[:,:3]
    
    # propagated orbit
    # names=['fb1','b','fb2','c','fb3','d','fb4','e','fb5','f','fb6','g','fb7','h']

    # op=np.loadtxt('a.csv',delimiter=',')[:,:3]
    
    # for name in names :
    #     data=np.loadtxt(name+'.csv',delimiter=',')[:,:3]        
    #     op=np.concatenate((op,data))
    
    # plot orbits
    t.plot_orbits([psp_rs1,psp_rs2,psp_rs3,psp_rs4,psp_rs5,psp_rs6,psp_rs7,psp_rs8],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Orbites successives de PSP',labels=['a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    
    # pao=ao([psp_rs,op1.rs,op2.rs],times,planets=[pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE','PSP Simulation Perts','PSP Simulation'],fade=False,figsize=figsize,view_init=(90,90))
    # pao=ao([psp_rs,op.rs[:STEPS,:]],times,planets=[pd.earth,pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE','Propagated orbit'],fade=False,figsize=figsize,view_init=(90,90))
    # pao=ao([psp_rs],times,planets=[pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE'],fade=False,figsize=figsize,view_init=(90,90))
    
