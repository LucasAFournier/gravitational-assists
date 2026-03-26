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
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
import spice_tools as st
from animation_tools2 import plot_animated_orbits as ao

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
STEPS=int(spice_date1-spice_date0)//(3600)+1
ind0=int(spice_date0-spice_date_ref)//(3600)+1
n_per_frame=600

# perturbations
perts=null_perts()
perts['n_bodies']=[pd.venus]
mass=1000 # kg

if __name__=='__main__' :   
    
    mkspk_file='Parker_Solar_Probe_3_input_file.txt'

    
    with open('../data/mkspk_files/'+mkspk_file,'r') as f:
            mkspk_lines=f.readlines()
    
    pd.psp['ephemeris']=np.zeros((STEPS,6))
    
    for i in range(STEPS) :
        pd.psp['ephemeris'][i,:3]=mkspk_lines[3*(ind0+i)+1].strip().split()
        pd.psp['ephemeris'][i,3:]=mkspk_lines[3*(ind0+i)+2].strip().split()

    
    # load metakernel for solar system ephemeris
    # spice.furnsh('../data/spice_data/psp_kernel.tm')      
    
    # get data from ephemeris file
    # ids,names,tcs_sec,tcs_cas=st.get_objects(['../data/spice_data/Parker_Solar_Probe_0.spk'],keywords=['SOLAR'],display=True)
    
    # tcs_sec=(587333820,803272620)
    
    # create time array for ephemeris data for all bodies (assume all are the same)
    times=st.tc2array((spice_date0,spice_date1),STEPS)

    # ephemeris of PSP
    # psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,FRAME,OBSERVER)
    # psp_rs=psp_states[:,:3]
    
    # ephemeris of Venus
    # venus_states=st.get_ephemeris_data('VENUS BARYCENTER',times,FRAME,OBSERVER)
    
    # initial conditions
    # state0=psp_states[0].tolist()
    
    # op=OP(state0,times[-1]-times[0],times[1]-times[0],coes=False,date0=date0,propagator='dopri5',perts=perts,mass0=mass)
    
    # plot distance to Venus
    t.plot_distance(pd.psp['ephemeris'][:,:3],times,planet=pd.venus,hours=True)
    # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)    
    
    # plot altitude
    t.plot_alts(pd.psp['ephemeris'][:,:3],times-times[0],hours=True)
    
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
    
    plt.show()
