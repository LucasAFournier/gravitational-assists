##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
import math as m
#from scipy.integrate import ode
import spiceypy as spice

from python_tools import spice_tools as st
from python_tools import velocity_space_plot as vsp
from python_tools import planetary_data as pd
from python_tools import tools as t

plt.style.use('default')
##################################################

AU2km=1.4959787e8 # AU to km

figsize=(8,8)

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# date of launch
date_ref='2018-Aug-12 08:17:00.0000 TDB'

spice.furnsh('../data/spice_data/latest_leapseconds.tls')

date_1=spice.str2et(date_ref)

date_2=date_1+52*3600*24
date_3=date_1+502*3600*24
date_4=date_1+700*3600*24
date_5=date_1+924*3600*24
date_6=date_1+1162*3600*24
date_7=date_1+1836*3600*24

times=[date_2,date_3,date_4,date_5,date_6,date_7]

v0=35.02 # Venus [km.s-1]
R=0.723
  
# v0=29.783 # Terre [km.s-1]
# R=1

levels1=[0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.2,0.3,0.4,0.6,0.7,0.8,0.91,0.92,0.93,0.94,0.95,0.96,0.97,0.98]

levels2=[1.02,1.03,1.04,1.05,1.06,1.07,1.08,1.09,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,3,4,5,6,7,8,9]

labeled_levels1=[0.046,0.207]
labeled_levels2=[1.01]

manual_labeled_positions1=[(12.65,51.9),(27.47,48.78)]
manual_labeled_positions2=[(5.6,26.0)]


# labeled_levels1=[0.046,0.207,0.723]
# labeled_levels2=[1.01]

# manual_labeled_positions1=[(9,44.5),(19.5,42.9),(41,29.1)]
# manual_labeled_positions2=[(4.4,4.28)]

if __name__=='__main__' :   
    
    # load metakernel for solar system ephemeris
    # spice.furnsh('../data/spice_data/psp_kernel_1.tm')      

    # ephemeris of PSP
    # psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,"ECLIPJ2000",OBSERVER)
    
    
    # psp_v_r=np.array([abs(np.dot(psp_states[i,:3],psp_states[i,3:])/t.norm(psp_states[i,:3])) for i in range(len(times))])
    # psp_v_phi=np.array([t.norm(np.cross(psp_states[i,:3],psp_states[i,3:])/t.norm(psp_states[i,:3])) for i in range(len(times))])
    
    # psp_v_r_rel=psp_v_r/v0
    # psp_v_phi_rel=psp_v_phi/v0
    
    plot=vsp.velocity_space(labeled_levels=[labeled_levels1,labeled_levels2],manual_labeled_positions=[manual_labeled_positions1,manual_labeled_positions2],labels=True,v0=v0,R=R,manual=False,xticks=[11.6,35.02],title='Espace des vitesses',figsize=figsize)
    
    # plot.add_vector((v0,0),color='blue',label='$v_e$',width=0.01*v0)

    plot.add_vector(vector=(24.04-35.02,20.66),anchor=(v0,0),label=r"$\Delta v$",color='C3',width=0.01*v0)
    
    # scattering arc
    theta=np.arange(0,np.pi,0.005)
    x=[35.02+(35.02-11.6)*np.cos(theta) for theta in theta]
    y=[(35.02-11.6)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dashed',linewidth=1.5,color='C3',alpha=0.7,zorder=2)
    
    plt.scatter([35.02+(35.02-11.6)*np.cos(np.pi-n*9.7*np.pi/180) for n in range(16)],[(35.02-11.6)*np.sin(np.pi-n*9.7*np.pi/180) for n in range(16)],color='black',s=20,marker='2',zorder=3)
    
    def f(x):
        return v0*np.sqrt(2-x**(-2/3))
    
    #plot.save('EV2')
    
    # for i in range(len(times)):
    #     plot.add_vector((psp_v_phi_rel[i],psp_v_r_rel[i]))
    