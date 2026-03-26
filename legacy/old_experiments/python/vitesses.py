##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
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

figsize=(6.5,3)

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
    
    ephemeris_a=[1.091021242735099941e+08,-9.059430272635996342e+06,-6.331236822285530157e+06,-1.801308533363792819e+01,2.534440021181235636e+01,-7.380247033632959530e-01,5.917823400043201447e+08]    
    ephemeris_b=[1.090718583740964979e+08,-8.996150607166871428e+06,-6.408492361603033729e+06,-1.681353117012229248e+01,2.303275395005214676e+01,9.843938010001758165e-01,6.306119400358343124e+08]
    ephemeris_c=[7.235177719076685607e+07,-8.022200399068845809e+07,-5.275995068863689899e+06,2.617281115506022715e+01,1.806229356549274856e-01,-1.508138743493937284e+00,6.476651399961948395e+08]
    ephemeris_d=[7.255538212869586051e+07,-8.023174717795203626e+07,-5.288163413492270745e+06,2.240590384691908810e+01,4.611669790406207059e-01,-1.280912061521827017e+00,6.670799400159502029e+08]
    ephemeris_e=[9.690752332810328901e+07,-5.040668674773588777e+07,-6.283986511054897681e+06,-3.205930574305637659e+00,1.856389049210139319e+01,4.397142322811025128e-01,6.876035399857091904e+08]
    ephemeris_f=[9.681930136617475748e+07,-5.031305526578430831e+07,-6.277775762573233806e+06,-1.633441848603086388e+00,1.636455716538079486e+01,3.252394486315040023e-01,7.458443400334882736e+08]
    ephemeris_g=[8.625428684222157300e+07,-6.559697166049616784e+07,-5.877617085118781775e+06,1.376004908590835640e+01,5.766565275653636746e+00,-7.147834756948159285e-01,7.841447400197267532e+08]
    ephemeris_h=[1.864078666863251105e+07,-4.596733852849181741e+07,-1.707177664104050491e+06,4.267809120452751870e+01,-3.513193189899698154e+01,-2.945084857963235159e+00,7.889615400002288818e+08]
    ephemeris_fb1=[1.075152632923305333e+08,-6.947333720778973773e+06,-6.336387327190014534e+06,-1.849784337284882341e+01,2.328139114256990894e+01,6.068369845192218559e-01,5.918687999205993414e+08]
    ephemeris_fb2=[1.075367059595685899e+08,-7.007321402821310796e+06,-6.306938468763650395e+06,-1.707297462706335978e+01,2.111485938059106715e+01,1.176207247719069704e+00,6.306983999205993414e+08]
    ephemeris_fb3=[7.437907977454113960e+07,-8.013032526532013714e+07,-5.391267374321366660e+06,1.978885386776475741e+01,1.961056353916409201e+00,-1.103256841949525224e+00,6.477515999205993414e+08]
    ephemeris_fb4=[7.428196618462255597e+07,-8.010267883518855274e+07,-5.385993343787353486e+06,1.711353653048421464e+01,2.742005547255890185e+00,-9.558746034923167878e-01,6.671663999205993414e+08]
    ephemeris_fb5=[9.661191379021251202e+07,-4.884725228269217908e+07,-6.245240322260913439e+06,-3.407752546066292521e+00,1.752087010970859993e+01,4.410766792940808423e-01,6.876899999205993414e+08]
    ephemeris_fb6=[9.668051241684482992e+07,-4.896362909845680743e+07,-6.250721985876630060e+06,-1.661220624099428722e+00,1.550290463281785058e+01,3.113191995596846229e-01,7.459307999205993414e+08]
    ephemeris_fb7=[8.732226286382940412e+07,-6.477945498496477306e+07,-5.928231467622438446e+06,6.057784968925401969e+00,1.031572158688873841e+01,-2.077425095970103774e-01,7.842311999205993414e+08]
    
    v_a=ephemeris_a[3:6]
    v_b=ephemeris_b[3:6]
    v_c=ephemeris_c[3:6]
    v_d=ephemeris_d[3:6]
    v_e=ephemeris_e[3:6]
    v_f=ephemeris_f[3:6]
    v_g=ephemeris_g[3:6]
    v_h=ephemeris_h[3:6]
    v_fb1=ephemeris_fb1[3:6]
    v_fb2=ephemeris_fb2[3:6]
    v_fb3=ephemeris_fb3[3:6]
    v_fb4=ephemeris_fb4[3:6]
    v_fb5=ephemeris_fb5[3:6]
    v_fb6=ephemeris_fb6[3:6]
    v_fb7=ephemeris_fb7[3:6]
    
    r_a_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_a[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_b_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_b[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_c_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_c[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_d_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_d[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_e_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_e[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_f_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_f[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_g_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_g[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_h_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_h[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb1_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb1[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb2_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb2[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb3_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb3[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb4_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb4[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb5_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb5[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb6_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb6[-1],'ECLIPJ2000',OBSERVER)[:3]
    r_fb7_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb7[-1],'ECLIPJ2000',OBSERVER)[:3]
    
    v_a_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_a[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_b_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_b[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_c_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_c[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_d_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_d[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_e_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_e[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_f_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_f[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_g_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_g[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_h_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_h[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb1_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb1[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb2_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb2[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb3_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb3[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb4_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb4[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb5_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb5[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb6_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb6[-1],'ECLIPJ2000',OBSERVER)[3:]
    v_fb7_2=st.get_ephemeris_data('SOLAR PROBE PLUS',ephemeris_fb7[-1],'ECLIPJ2000',OBSERVER)[3:]
    
    alpha1=(180-62)*deg2rad
    alpha2=(180-55.5)*deg2rad
    alpha3=131.3*deg2rad
    alpha4=(180-39)*deg2rad
    alpha5=148.4*deg2rad
    alpha6=(180-25.5)*deg2rad
    alpha7=159.7*deg2rad
    
        # state0[3:6]=np.sin(alpha)*delta_v*e_r+(v0+np.cos(alpha)*delta_v)*e_theta
    
    e_r=r_a_2[:3]/t.norm(r_a_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_a_3=m.sqrt((-np.sin(alpha1)*delta_v-np.dot(e_r,v_a_2))**2+(v0+np.cos(alpha1)*delta_v-np.dot(e_theta,v_a_2))**2)/t.norm(v_a_2)
    e_r=r_b_2[:3]/t.norm(r_b_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_b_3=m.sqrt((-np.sin(alpha2)*delta_v-np.dot(e_r,v_b_2))**2+(v0+np.cos(alpha2)*delta_v-np.dot(e_theta,v_b_2))**2)/t.norm(v_b_2)
    e_r=r_c_2[:3]/t.norm(r_c_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_c_3=m.sqrt((np.sin(alpha3)*delta_v-np.dot(e_r,v_c_2))**2+(v0+np.cos(alpha3)*delta_v-np.dot(e_theta,v_c_2))**2)/t.norm(v_c_2)
    e_r=r_d_2[:3]/t.norm(r_d_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_d_3=m.sqrt((np.sin(alpha4)*delta_v-np.dot(e_r,v_d_2))**2+(v0+np.cos(alpha4)*delta_v-np.dot(e_theta,v_d_2))**2)/t.norm(v_d_2)
    e_r=r_e_2[:3]/t.norm(r_e_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_e_3=m.sqrt((-np.sin(alpha5)*delta_v-np.dot(e_r,v_e_2))**2+(v0+np.cos(alpha5)*delta_v-np.dot(e_theta,v_e_2))**2)/t.norm(v_e_2)
    e_r=r_f_2[:3]/t.norm(r_f_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_f_3=m.sqrt((-np.sin(alpha6)*delta_v-np.dot(e_r,v_f_2))**2+(v0+np.cos(alpha6)*delta_v-np.dot(e_theta,v_f_2))**2)/t.norm(v_f_2)
    e_r=r_g_2[:3]/t.norm(r_g_2[:3])
    e_theta=np.cross(np.array([0,0,1]),e_r)
    n_g_3=m.sqrt((np.sin(alpha7)*delta_v-np.dot(e_r,v_g_2))**2+(v0+np.cos(alpha7)*delta_v-np.dot(e_theta,v_g_2))**2)/t.norm(v_g_2)
    # e_r=r_h_2[:3]/t.norm(r_h_2[:3])
    # e_theta=np.cross(np.array([0,0,1]),e_r)
    # n_h_3=m.sqrt((np.sin(alpha7)*delta_v-np.dot(e_r,v_a_2))**2+(v0+np.cos(alpha1)*delta_v-np.dot(e_theta,v_a_2))**2)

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
    
    x=[1,4,7,10,13,16,19,22,25,28,31,34,37,40,43]
    x2=[0,6,12,18,24,30,36]
    
    plt.figure(figsize=figsize)
    
    plt.bar(x,[n_a,n_fb1,n_b,n_fb2,n_c,n_fb3,n_d,n_fb4,n_e,n_fb5,n_f,n_fb6,n_g,n_fb7,n_h])
    
    plt.bar(x2,[n_a_3,n_b_3,n_c_3,n_d_3,n_e_3,n_f_3,n_g_3])
    
    plt.xticks([0.5,3.5,6.5,9.5,12.5,15.5,18.5,21.5,24.5,27.5,30.5,33.5,36.5,39.5],labels=['a','fb1','b','fb2','c','fb3','d','fb4','e','fb5','f','fb6','g','fb7','h'])
    
    # t.plot_distance(op.rs[:len(times),:],times,planet=pd.venus,hours=True)
    # t.plot_distance(op.rs[:STEPS,:],np.array(times)-times[0],_cb_states=psp_rs,show_plot=True,days=True,title=str(perts['A_srp']))
    