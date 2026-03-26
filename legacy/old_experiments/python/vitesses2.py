##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
#import datetime
import math as m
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

figsize=(7,3)

# central body
cb=pd.sun

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# date of launch
# date_ref='2018-Aug-12 08:17:00.0000 TDB'

spice.furnsh('../data/spice_data/latest_leapseconds.tls')

n_per_frame=30

# colors=['#e55d87','#dc6bab','#c97dc9','#af8fe0','#91a0ed','#75aef1','#61baed','#5fc3e4']

colors=['C0','#E2DB1F','#DBBE3E','#D3A15D','#CC847C','#C4679C','#BD4ABB','#B52DDA','#AE10F9']

v0=35.02 # Venus [km.s-1]
delta_v=23.42 # Venus [km.s-1]

deg2rad=np.pi/180

if __name__=='__main__' :   

    # load mspiakernel for solar system ephemeris
    spice.furnsh('../data/spice_data/psp_kernel_1.tm')      
    
    array1=np.loadtxt('orbites.csv',delimiter=',')
    
    v_a=array1[0,3:6]
    v_b=array1[2,3:6]
    v_c=array1[4,3:6]
    v_d=array1[6,3:6]
    v_e=array1[8,3:6]
    v_f=array1[10,3:6]
    v_g=array1[12,3:6]
    v_h=array1[14,3:6]
    v_fb1=array1[1,3:6]
    v_fb2=array1[3,3:6]
    v_fb3=array1[5,3:6]
    v_fb4=array1[7,3:6]
    v_fb5=array1[9,3:6]
    v_fb6=array1[11,3:6]
    v_fb7=array1[13,3:6]
    
    r_a_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[0,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_b_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[2,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_c_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[4,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_d_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[6,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_e_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[8,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_f_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[10,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_g_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[12,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_h_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[14,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb1_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[1,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb2_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[3,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb3_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[5,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb4_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[7,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb5_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[9,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb6_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[11,-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb7_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[13,-1],'ECLIPJ2000',OBSERVER)[:3]
    
    v_a_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[0,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_b_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[2,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_c_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[4,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_d_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[6,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_e_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[8,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_f_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[10,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_g_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[12,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_h_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[14,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb1_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[1,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb2_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[3,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb3_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[5,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb4_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[7,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb5_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[9,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb6_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[11,-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb7_2=st.get_ephemeris_data('SOLAR PROBE PLUS',array1[13,-1],'ECLIPJ2000',OBSERVER)[3:]
    
    array2=np.loadtxt('orbites2.csv',delimiter=',')
    
    v_a_3=array2[0,3:6]
    v_b_3=array2[2,3:6]
    v_c_3=array2[4,3:6]
    v_d_3=array2[6,3:6]
    v_e_3=array2[8,3:6]
    v_f_3=array2[10,3:6]
    v_g_3=array2[12,3:6]    
    
    n_a_3=t.norm(v_a_3-v_a_2)/t.norm(v_a_2)
    n_b_3=t.norm(v_b_3-v_b_2)/t.norm(v_b_2)
    n_c_3=t.norm(v_c_3-v_c_2)/t.norm(v_c_2)
    n_d_3=t.norm(v_d_3-v_d_2)/t.norm(v_d_2)
    n_e_3=t.norm(v_e_3-v_e_2)/t.norm(v_e_2)
    n_f_3=t.norm(v_f_3-v_f_2)/t.norm(v_f_2)
    n_g_3=t.norm(v_g_3-v_g_2)/t.norm(v_g_2)
    
    alpha1=(180-62)*deg2rad
    alpha2=(180-55.5)*deg2rad
    alpha3=131.3*deg2rad
    alpha4=(180-39)*deg2rad
    alpha5=148.4*deg2rad
    alpha6=(180-25.5)*deg2rad
    alpha7=159.7*deg2rad
    alpha8=168.2*deg2rad
    
        # state0[3:6]=np.sin(alpha)*delta_v*e_r+(v0+np.cos(alpha)*delta_v)*e_theta
    
    e_r=r_a_2[:3]/t.norm(r_a_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_a_1=m.sqrt((-np.sin(alpha1)*delta_v-np.dot(e_r,v_a_2))**2+(v0+np.cos(alpha1)*delta_v-np.dot(e_theta,v_a_2))**2)/t.norm(v_a_2)
    e_r=r_b_2[:3]/t.norm(r_b_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_b_1=m.sqrt((-np.sin(alpha2)*delta_v-np.dot(e_r,v_b_2))**2+(v0+np.cos(alpha2)*delta_v-np.dot(e_theta,v_b_2))**2)/t.norm(v_b_2)
    e_r=r_c_2[:3]/t.norm(r_c_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_c_1=m.sqrt((np.sin(alpha3)*delta_v-np.dot(e_r,v_c_2))**2+(v0+np.cos(alpha3)*delta_v-np.dot(e_theta,v_c_2))**2)/t.norm(v_c_2)
    e_r=r_d_2[:3]/t.norm(r_d_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_d_1=m.sqrt((np.sin(alpha4)*delta_v-np.dot(e_r,v_d_2))**2+(v0+np.cos(alpha4)*delta_v-np.dot(e_theta,v_d_2))**2)/t.norm(v_d_2)
    e_r=r_e_2[:3]/t.norm(r_e_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_e_1=m.sqrt((-np.sin(alpha5)*delta_v-np.dot(e_r,v_e_2))**2+(v0+np.cos(alpha5)*delta_v-np.dot(e_theta,v_e_2))**2)/t.norm(v_e_2)
    e_r=r_f_2[:3]/t.norm(r_f_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_f_1=m.sqrt((-np.sin(alpha6)*delta_v-np.dot(e_r,v_f_2))**2+(v0+np.cos(alpha6)*delta_v-np.dot(e_theta,v_f_2))**2)/t.norm(v_f_2)
    e_r=r_g_2[:3]/t.norm(r_g_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_g_1=m.sqrt((np.sin(alpha7)*delta_v-np.dot(e_r,v_g_2))**2+(v0+np.cos(alpha7)*delta_v-np.dot(e_theta,v_g_2))**2)/t.norm(v_g_2)
    e_r=r_h_2[:3]/t.norm(r_h_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_h_1=m.sqrt((np.sin(alpha8)*delta_v-np.dot(e_r,v_h_2))**2+(v0+np.cos(alpha8)*delta_v-np.dot(e_theta,v_h_2))**2)/t.norm(v_h_2)

    # plot orbits
    # t.plot_orbits([psp_rs,psp_rs1,psp_rs2,psp_rs3,psp_rs4,psp_rs5,psp_rs6,psp_rs7,psp_rs8],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Simulation',labels=['PSP','a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    # t.plot_orbits([psp_rs,op_rs],planets=[pd.venus,pd.earth],steps=STEPS,spice_tspan=times,colors=colors,planet_colors=planet_colors,save_plot=False,title='Simulation',labels=['PSP','a','b','c','d','e','f','g','h'],planet_labels=['Venus','Terre'],figsize=figsize)
    
    n_a=t.norm(v_a-v_a_2)/t.norm(v_a_2)
    n_b=t.norm(v_b-v_b_2)/t.norm(v_b_2)
    n_c=t.norm(v_c-v_c_2)/t.norm(v_c_2)
    n_d=t.norm(v_d-v_d_2)/t.norm(v_d_2)
    n_e=t.norm(v_e-v_e_2)/t.norm(v_e_2)
    n_f=t.norm(v_f-v_f_2)/t.norm(v_f_2)
    n_g=t.norm(v_g-v_g_2)/t.norm(v_g_2)
    n_h=t.norm(v_h-v_h_2)/t.norm(v_h_2)
    n_fb1=t.norm(v_fb1-v_fb1_2)/t.norm(v_fb1_2)
    n_fb2=t.norm(v_fb2-v_fb2_2)/t.norm(v_fb2_2)
    n_fb3=t.norm(v_fb3-v_fb3_2)/t.norm(v_fb3_2)
    n_fb4=t.norm(v_fb4-v_fb4_2)/t.norm(v_fb4_2)
    n_fb5=t.norm(v_fb5-v_fb5_2)/t.norm(v_fb5_2)
    n_fb6=t.norm(v_fb6-v_fb6_2)/t.norm(v_fb6_2)
    n_fb7=t.norm(v_fb7-v_fb7_2)/t.norm(v_fb7_2)
    
    x1=[0,4,8,12,16,20,24]
    x2=[1,5,9,13,17,21,25]
    x3=[2,6,10,14,18,22,26]
    
    plt.figure(figsize=figsize)
    
    plt.ylabel('$\Delta v/v$')
    
    plt.bar(x1,[n_a_1,n_b_1,n_c_1,n_d_1,n_e_1,n_f_1,n_g_1],label='theorique')
    plt.bar(x2,[n_a,n_b,n_c,n_d,n_e,n_f,n_g],label='simulation 1')    
    plt.bar(x3,[n_a_3,n_b_3,n_c_3,n_d_3,n_e_3,n_f_3,n_g_3],label='simulation 2')
    
    plt.legend()
    
    plt.xticks([1,5,9,13,17,21,25],labels=['a','b','c','d','e','f','g'])
    
    matplotlib.use("pgf")
    matplotlib.rcParams.update({
    "pgf.texsystem": "pdflatex",
    'font.family': 'serif',
    'text.usetex': True,
    'pgf.rcfonts': False,
    })
    plt.savefig('../LateX/figures/vitesses2b.pgf',dpi=1000)
    
    # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)
    # t.plot_distance(op.rs[:STEPS,:],np.array(times)-times[0],_cb_states=psp_rs,show_plot=True,days=True,title=str(perts['A_srp']))
    