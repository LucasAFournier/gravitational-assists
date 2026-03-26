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

plt.style.use('default')
# plt.style.use('dark_background')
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

date2='2018-Oct-03 20:00:00.0000 TDB'
date3='2019-Dec-26 06:00:00.0000 TDB'
date4='2019-Dec-27 06:00:00.0000 TDB'
date5='2020-Jul-10 15:00:00.0000 TDB'
date6='2020-Jul-11 15:00:00.0000 TDB'
date7='2021-Feb-20 08:00:00.0000 TDB'
date8='2021-Feb-21 08:00:00.0000 TDB'
date9='2021-Oct-15 21:00:00.0000 TDB'
date10='2021-Oct-16 21:00:00.0000 TDB'
date11='2023-Aug-20 23:00:00.0000 TDB'
date12='2023-Aug-21 23:00:00.0000 TDB'
date13='2024-Nov-06 06:00:00.0000 TDB'
date14='2024-Nov-07 06:00:00.0000 TDB'
date15='2025-Jan-01 00:00:00.0000 TDB'

spice.furnsh('../data/spice_data/latest_leapseconds.tls')

spice_date2=spice.str2et(date2)
spice_date3=spice.str2et(date3)
spice_date4=spice.str2et(date4)
spice_date5=spice.str2et(date5)
spice_date6=spice.str2et(date6)
spice_date7=spice.str2et(date7)
spice_date8=spice.str2et(date8)
spice_date9=spice.str2et(date9)
spice_date10=spice.str2et(date10)
spice_date11=spice.str2et(date11)
spice_date12=spice.str2et(date12)
spice_date13=spice.str2et(date13)
spice_date14=spice.str2et(date14)
spice_date15=spice.str2et(date15)

spice_dates_li=[spice_date4,spice_date6,spice_date8,spice_date10,spice_date12,spice_date14]

STEPS2=int((spice_date3-spice_date2)/60)
STEPS3=int((spice_date5-spice_date4)/60)
STEPS4=int((spice_date7-spice_date6)/60)
STEPS5=int((spice_date9-spice_date8)/60)
STEPS6=int((spice_date11-spice_date10)/60)
STEPS7=int((spice_date13-spice_date12)/60)
STEPS8=int((spice_date15-spice_date14)/60)

STEPS_li=[STEPS3,STEPS4,STEPS5,STEPS6,STEPS7,STEPS8]

deg2rad=np.pi/180

# alpha1=(180-62)*deg2rad
alpha2=(180-55.5)*deg2rad
alpha3=131.3*deg2rad
alpha4=(180-39)*deg2rad
alpha5=148.4*deg2rad
alpha6=(180-25.5)*deg2rad
alpha7=159.7*deg2rad
alpha8=168.2*deg2rad

alpha_li=[alpha3,alpha4,alpha5,alpha6,alpha7,alpha8]

v0=35.02 # Venus [km.s-1]
delta_v=23.42 # Venus [km.s-1]

# colors=['#e55d87','#dc6bab','#c97dc9','#af8fe0','#91a0ed','#75aef1','#61baed','#5fc3e4']

colors=['C0','#E2DB1F','#DBBE3E','#D3A15D','#CC847C','#C4679C','#BD4ABB','#B52DDA','#AE10F9']

planet_colors=['lightgreen','lightblue']

# perturbations
perts=null_perts()
perts['n_bodies']=[]
perts['srp']=False
mass=665 # kg

if __name__=='__main__' :   

    # load mspiakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel_1.tm')      
    
    times2=st.tc2array((spice_date2,spice_date3),STEPS2)
    times3=st.tc2array((spice_date4,spice_date5),STEPS3)
    times4=st.tc2array((spice_date6,spice_date7),STEPS4)
    times5=st.tc2array((spice_date8,spice_date9),STEPS5)
    times6=st.tc2array((spice_date10,spice_date11),STEPS6)
    times7=st.tc2array((spice_date12,spice_date13),STEPS7)
    times8=st.tc2array((spice_date14,spice_date15),STEPS8)
    
    times_li=[times3,times4,times5,times6,times7,times8]

    # initial conditions
    state0=st.get_ephemeris_data('SOLAR PROBE PLUS',times2[0],'ECLIPJ2000',OBSERVER)
    print(state0)
    e_r=state0[:3]/t.norm(state0[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    state0[3:6]=np.sin(alpha2)*delta_v*e_r+(v0+np.cos(alpha2)*delta_v)*e_theta
    state0=state0.tolist()
    
    # propagated orbit
     # classic
    op_rs=OP(state0,times2[-1]-times2[0],STEPS2,date0=spice_date2,propagator='lsoda',perts=perts,rectification_param=0,mass=mass).rs
    times=times2
    
    for i in range(6):
        # initial conditions
        state0=st.get_ephemeris_data('SOLAR PROBE PLUS',times_li[i][0],'ECLIPJ2000',OBSERVER)
        e_r=state0[:3]/t.norm(state0[:3])
        e_theta=np.cross(np.array([0,0,1]),e_r)
        state0[3:6]=np.sin(alpha_li[i])*delta_v*e_r+(v0+np.cos(alpha_li[i])*delta_v)*e_theta
        state0=state0.tolist()
        
        op_rs=np.vstack((op_rs,OP(state0,times_li[i][-1]-times_li[i][0],STEPS_li[i],date0=spice_dates_li[i],propagator='lsoda',perts=perts,rectification_param=0,mass=mass).rs))
        times=np.hstack((times,times_li[i]))
    
    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,"ECLIPJ2000",OBSERVER)
    psp_rs=psp_states[:,:3]
    
    # plot orbits
    # t.plot_orbits([psp_rs,psp_rs1,psp_rs2,psp_rs3,psp_rs4,psp_rs5,psp_rs6,psp_rs7,psp_rs8],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Simulation',labels=['PSP','a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    # t.plot_orbits([psp_rs,op_rs],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Simulation',labels=['PSP','a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    
    # plot distance
    t.plot_distance(li_states=[op_rs],_cb_states=psp_rs,_ts=times,days=True,meters=False,figsize=figsize,save_plot=False,title='distance3')
    
    # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)
    # t.plot_distance(op.rs[:STEPS,:],np.array(times)-times[0],_cb_states=psp_rs,show_plot=True,days=True,title=str(perts['A_srp']))
    