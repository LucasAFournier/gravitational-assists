##################################################
# import package
import numpy as np
#import matplotlib.pyplot as plt
#import datetime
import math as m
#from scipy.integrate import ode
#from mpl_toolkits.mplot3d import Axes3D
import spiceypy as spice

# import data
from sys import path
path.append('..\python_tools')
import planetary_data as pd
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
import spice_tools as st

#plt.style.use('dark_background')
##################################################

## PROBLEME DE LA DATE ?? ##

# time parameters
tspan=3600*24*5 # sec
dt=10.0 # sec
date0='2018-Oct-02 12:00:00.0000 TDB' # 2018-Aug-12 08:17:00.0000 TDB

# central body
cb=pd.sun

# total steps of ephemeris data
# STEPS=int(tspan/dt)
STEPS=100000
# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# perturbations
perts=null_perts()
perts['n_bodies']=[pd.venus]

 19183815.4116        -106553224.7          7158889.209

if __name__=='__main__':
    
    # load metakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel.tm')
    
    # get data from ephemeris file
    ids,names,tcs_sec,tcs_cas=st.get_objects(['../data/spice_data/Parker_Solar_Probe_0.spk'],display=True,keywords=['SOLAR'])

    # create time array for ephemeris data for all bodies (assume all are the same)
    times=st.tc2array((591753669.1823454,591753669.1823454+500000),STEPS)
    
    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,FRAME,OBSERVER)
    psp_rs=psp_states[:,:3]
    psp_coes=t.calculate_coes(psp_states,mu=cb['mu'])
    
    # initial conditions
    state0=psp_states[0].tolist()
    
    op=OP(state0,times[-2]-times[0],times[1]-times[0],coes=False,date0=date0,propagator='dopri5',perts=perts)
    
    # initial conditions
    # state0=[1.117903448609919E+08, -1.194896975600585E+07, -6.214842236418361E+06, -1.634153702232448E+01,  2.518754386204726E+01, -8.316055312280568E-01]
    #2018-Aug-12 08:17:00.0000 TDB - [1.150341392483732E+08, -9.772947445979238E+07, -1.523523024118692E+04, 8.759834251371698E+00,  1.195929781926867E+01, -2.693655069154978E+00]
    #2018-Oct-01 00:17:00.0000 TDB - [1.117903448609919E+08, -1.194896975600585E+07, -6.214842236418361E+06, -1.634153702232448E+01,  2.518754386204726E+01, -8.316055312280568E-01]
 
    # op=OP(state0,tspan,dt,coes=False,date0=date0,propagator='dopri5',perts=perts)
    op.calculate_coes()
    op.plot_coes(days=True,show_plot=True,rel=False)
    # op.plot_orbits(show_plot=True)
    # op.plot_distance(body=pd.venus,show_plot=True,days=True,AU=True)
    # op.plot_velocity_space(body=pd.venus,show_plot=True)
    # op.plot_alts(show_plot=True,save_plot=True,days=True,AU=True,figsize=(5,5))
    
    # times array        
    # times=st.tc2array(tcs_sec[0],STEPS)
    
    # calculate times, states and COEs for PSP
    # psp_ts_list=st.tc2list(tcs_sec[-1],STEPS)
    
    # plot apoaspe/periapse, altitude and COEs
    # t.plot_apoapse_periapse(psp_coes,psp_ts_list,show_plot=True,days=True,AU=False)
    # t.plot_alts(psp_states,psp_ts_list,days=True,AU=True,show_plot=True)
    t.plot_coes(psp_coes,op.ts,days=True,AU=True,show_plot=True,rel=False)
    # t.plot_velocity_space(psp_states,show_plot=True,mu=cb['mu'],AU=False)
    # t.plot_energy(psp_states,show_plot=True,AU=False)
    # t.plot_energy_time(psp_states,show_plot=True,AU=False)
    # t.plot_distance(psp_states,op.spice_tspan,planet=pd.venus,show_plot=True,days=True,AU=True)
    
    # ts=np.linspace(0,op.tspan,op.n_steps)
    
    # t.plot_alts(psp_rs,ts,show_plot=True,days=True,AU=True)
    
    # t.time_plot(np.linalg.norm(psp_rs,axis=1).reshape((op.n_steps,1))-op.alts,ts,show_plot=True,AU=True,days=True)
    
    # op.plot_orbits(rs_list=[psp_rs],show_plot=True,AU=True)