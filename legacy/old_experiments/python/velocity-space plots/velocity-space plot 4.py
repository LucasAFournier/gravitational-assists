##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
import math as m
#from scipy.integrate import ode
import spiceypy as spice
from matplotlib.lines import Line2D

# import data
from sys import path
path.append('../python_tools')
import spice_tools as st
import velocity_space_plot as vsp
import planetary_data as pd
import tools as t

plt.style.use('default')
##################################################

AU2km=1.4959787e8 # AU to km

figsize=(3.5,3.5)

v0=35.02 # Venus [km.s-1]
R=0.723 # Venus [UA]
  

# labeled_levels1=[0.046,0.207]
# labeled_levels2=[1.01]
labeled_levels1=[0.046]
labeled_levels2=[]

# manual_labeled_positions1=[(12.65,51.9),(27.47,48.78)]
# manual_labeled_positions2=[(5.6,26.0)]
manual_labeled_positions1=[(12.65,51.9)]
manual_labeled_positions2=[]

# labeled_levels1=[0.046,0.207,0.723]
# labeled_levels2=[1.01]

# manual_labeled_positions1=[(9,44.5),(19.5,42.9),(41,29.1)]
# manual_labeled_positions2=[(4.4,4.28)]

if __name__=='__main__' :   
    
    plot=vsp.velocity_space(labeled_levels=[labeled_levels1,labeled_levels2],manual_labeled_positions=[manual_labeled_positions1,manual_labeled_positions2],labels=True,v0=v0,R=R,manual=False,xticks=[11.6,35.02],title='Espace des vitesses',figsize=figsize)
    
    plot.add_vector(vector=(24.04-35.02+0.05,20.66-0.05),anchor=(v0,0),label=r"$\Delta v_v$",width=0.01*v0,color='C3')
    
    # scattering arc
    thetas=np.arange(0,np.pi,0.005)
    x=[35.02+(35.02-11.6)*np.cos(theta) for theta in thetas]
    y=[(35.02-11.6)*np.sin(theta) for theta in thetas]
    plt.plot(x,y,linestyle='dashed',linewidth=1.5,color='C3',alpha=0.7,zorder=2)
    
    theta=9.7/180*m.pi # angle maximal [rad]
    
    for i in range(24):
        plt.plot([v0,35.02+(35.02-11.6)*np.cos(m.pi-i*theta)],[0,(35.02-11.6)*np.sin(m.pi-i*theta)],linewidth=1,color='C3',alpha=0.3,zorder=3)
    
    plot.save('EV4b')
    