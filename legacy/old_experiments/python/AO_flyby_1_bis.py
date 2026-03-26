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

# flyby1='2018-Oct-03 08:00:00.0000 TDB'
# flyby2='2019-Dec-26 18:00:00.0000 TDB'
# flyby3='2020-Jul-11 03:00:00.0000 TDB'
# flyby4='2021-Feb-20 20:00:00.0000 TDB'
# flyby5='2021-Oct-16 09:00:00.0000 TDB'
# flyby6='2023-Aug-21 11:00:00.0000 TDB'
# flyby7='2024-Nov-06 18:00:00.0000 TDB'

li=[{
'name':'a_2',
'date0':'2018-Aug-15 00:00:00.0000 TDB',
'date1':'2018-Oct-02 20:00:00.0000 TDB'

},{
'name':'fb1_2',
'date0':'2018-Oct-02 20:00:00.0000 TDB',
'date1':'2018-Oct-03 20:00:00.0000 TDB'
},{
'name':'b_2',
'date0':'2018-Oct-03 20:00:00.0000 TDB',
'date1':'2019-Dec-26 06:00:00.0000 TDB'
},{
'name':'fb2_2',
'date0':'2019-Dec-26 06:00:00.0000 TDB',
'date1':'2019-Dec-27 06:00:00.0000 TDB'
},{
'name':'c_2',
'date0':'2019-Dec-27 06:00:00.0000 TDB',
'date1':'2020-Jul-10 15:00:00.0000 TDB'
},{
'name':'fb3_2',
'date0':'2020-Jul-10 15:00:00.0000 TDB',
'date1':'2020-Jul-11 15:00:00.0000 TDB'
},{
'name':'d_2',
'date0':'2020-Jul-11 15:00:00.0000 TDB',
'date1':'2021-Feb-20 08:00:00.0000 TDB'
},{
'name':'fb4_2',
'date0':'2021-Feb-20 08:00:00.0000 TDB',
'date1':'2021-Feb-21 08:00:00.0000 TDB'
},{
'name':'e_2',
'date0':'2021-Feb-21 08:00:00.0000 TDB',
'date1':'2021-Oct-15 21:00:00.0000 TDB'
},{
'name':'fb5_2',
'date0':'2021-Oct-15 21:00:00.0000 TDB',
'date1':'2021-Oct-16 21:00:00.0000 TDB'
},{
'name':'f_2',
'date0':'2021-Oct-16 21:00:00.0000 TDB',
'date1':'2023-Aug-20 23:00:00.0000 TDB'
},{
'name':'fb6_2',
'date0':'2023-Aug-20 23:00:00.0000 TDB',
'date1':'2023-Aug-21 23:00:00.0000 TDB'
},{
'name':'g_2',
'date0':'2023-Aug-21 23:00:00.0000 TDB',
'date1':'2024-Nov-06 06:00:00.0000 TDB'
},{
'name':'fb7_2',
'date0':'2024-Nov-06 06:00:00.0000 TDB',
'date1':'2024-Nov-07 06:00:00.0000 TDB'
},{
'name':'h_2',
'date0':'2024-Nov-07 06:00:00.0000 TDB',
'date1':'2025-Jan-01 00:00:00.0000 TDB'
}]

   
spice.furnsh('../data/spice_data/latest_leapseconds.tls')
# load mspiakernel for solar system ephemeris
spice.furnsh('../data/spice_data/psp_kernel_1.tm')      
        

# perturbations
perts=null_perts()
perts['n_bodies']=[pd.venus,pd.earth,pd.jupiter]
perts['srp']=True
mass=665 # kg

# random
# d_min=pd.venus['radius']*1.67 # km

# deg2rad=np.pi/180
# rad2deg=1/deg2rad

# v0=35.02 # Venus [km.s-1]
# delta_v=23.4 # Venus [km.s-1]
# alpha=119.7*deg2rad # angle [rad]

if __name__=='__main__' :   
    
    booleen=True
    
    for dic in li:
        
        name=dic['name']
        date0=dic['date0']
        date1=dic['date1']
        
        spice_date0=spice.str2et(date0)
        spice_date1=spice.str2et(date1)
    
        if len(name)==3:
            # total steps of ephemeris data
            STEPS=int((spice_date1-spice_date0)/500)
        else : STEPS=int(24*3600/10)
        
        # create time array for ephemeris data for all bodies (assume all are the same)
        times=st.tc2array((spice_date0,spice_date1),STEPS)
        
        # ephemeris of Venus
        # venus_states=st.get_ephemeris_data('VENUS BARYCENTER',times,'ECLIPJ2000',OBSERVER)
    
        # initial conditions
        state0=st.get_ephemeris_data('SOLAR PROBE PLUS',times[0],'ECLIPJ2000',OBSERVER)
        # e_r=state0[:3]/t.norm(state0[:3])
        # e_theta=np.cross(np.array([0,0,1]),e_r)
        # state0[3:6]=np.sin(alpha)*delta_v*e_r+(v0+np.cos(alpha)*delta_v)*e_theta
        state0=state0.tolist()
        
        # propagated orbit
         # classic
        op1=OP(state0,times[-1]-times[0],STEPS,date0=spice_date0,propagator='lsoda',perts=perts,rectification_param=0.001,mass=mass)
         # no perts
        # op2=OP(state0,times[-1]-times[0],STEPS,date0=spice_date0,propagator='lsoda',rectification_param=0.001,mass=mass)
         # rectification
        # op=OP(state0,times[-1]-times[0],STEPS,coes=False,date0=spice_date0,propagator='lsoda',perts=perts,rectification_ephemeris=psp_states)
        
        # plot COEs
        # op.calculate_coes()
        # op.plot_coes(show_plot=True,days=True)   
        # psp_coes=t.calculate_coes(psp_states)
        # t.plot_coes(psp_coes,times-times[0],save_plot=False,title='Parametres orbitaux',figsize=figsize,show_plot=False,days=True,rel=False)
        
        # plot distance
        # t.plot_distance(pd.psp['ephemeris'][:,:3],times,planet=pd.venus,hours=True)
        # t.plot_distance(psp_rs,times,planet=pd.venus)
        # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)
        # t.plot_distance(op.rs[:STEPS,:],np.array(times)-times[0],_cb_states=psp_rs,show_plot=True,days=True,title=str(perts['A_srp']))
        # t.plot_distance(op1.rs,times,_cb_states=psp_rs,show_plot=True,hours=True,title='Perts')
        # t.plot_distance(op2.rs,times,_cb_states=psp_rs,show_plot=True,hours=True,title='No Perts')
        
        # plot altitude
        # t.plot_alts(pd.psp['ephemeris'][:,:3],times-times[0],hours=True)
        # t.plot_alts(psp_states[:,:3],times-times[0],days=True)
        
        # plot velocity
        # t.plot_velocity(psp_states,times-times[0],hours=True,show_plot=True)
        # t.plot_velocity(op1.rs,times-times[0],hours=True,show_plot=True)
        
        # plot acceleration
        # t.plot_acceleration(psp_states[:,:3],times-times[0],hours=True,show_plot=True)#,title='Actual acceleration vs. time [Oct-02,Nov-04]',save_plot=True,dpi=1000)
        # t.plot_acceleration(op.rs[:len(times),:],times-times[0],hours=True,show_plot=True)
        # theoric_a=t.calculate_theoric_acceleration(psp_rs,times,planets=[pd.venus])
        # a=t.calculate_acceleration(psp_rs,times)
        # t.plot_distance(theoric_a,times[0:-2]-times[0],_cb_states=a,days=True)#,title='Difference between theoric and actual acceleration vs. time ($km.s^-1$) [Oct-02,Nov-04]',save_plot=True,dpi=1000)
    
        # plot apoapse and periapse
        # t.plot_apoapse_periapse(psp_coes,times-times[0],save_plot=True,days=True,AU=True,title='Apohelie et perihelie en fonction du temps',figsize=(4,4))
    
        # plot delta v
        # op.plot_delta_v(days=True,show_plot=True,save_plot=False)
        
        # plot orbits
        # t.plot_orbits([psp_rs,op1.rs],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,labels=['PSP','PSP w/ perts'],n_per_frame=n_per_frame)
        # pao=ao([psp_rs,op1.rs,op2.rs],times,planets=[pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE','PSP Simulation Perts','PSP Simulation'],fade=False,figsize=figsize,view_init=(90,90))
        # pao=ao([psp_rs,op.rs[:STEPS,:]],times,planets=[pd.earth,pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE','Propagated orbit'],fade=False,figsize=figsize,view_init=(90,90))
        # pao=ao([psp_rs],times,planets=[pd.venus],n_per_frame=n_per_frame,cb=cb,labels=['PARKER SOLAR PROBE'],fade=False,figsize=figsize,view_init=(90,90))
        
        # launch animation
        # ani=FuncAnimation(fig=pao.fig,func=ao.animation_update,frames=range(pao.n_steps),fargs=(pao,),interval=50)
        
        # save animation
        # ani.save('../data/gifs/PSPbeam1.gif',writer='imagemagick',fps=5,dpi=300)
        
        # save ephemeris to CSV
        # ts=np.array([[x] for x in op1.ts])
        # ephemeris=np.hstack([op1.ys,ts])
        
        ephemeris=np.hstack((op1.rs,np.array([times]).T))
        
        if booleen :
            booleen=False
            array=ephemeris
        else :
            array=np.vstack((array,ephemeris))
    
    date0=dic['date0']
    
    spice_date0=spice.str2et(date0)
    
    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris[:,-1],"ECLIPJ2000",OBSERVER)
    psp_rs=psp_states[:,:3]
        
    t.plot_orbits([array,psp_rs],steps=STEPS,spice_tspan=ephemeris[-1,:],save_plot=False,title='Orbites successives de PSP',figsize=figsize)
    
    # np.savetxt('orbites5.csv',array,delimiter=',')
        
