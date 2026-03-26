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

figsize=(3.5,3.5)

v0=35.02 # Venus [km.s-1]
R=0.723 # Venus [UA]
  
labeled_levels1=[0.046,0.207]
labeled_levels2=[1.01]

manual_labeled_positions1=[(12.65,51.9),(27.47,48.78)]
manual_labeled_positions2=[(5.6,26.0)]

if __name__=='__main__' :   
    
    plot=vsp.velocity_space(labeled_levels=[labeled_levels1,labeled_levels2],manual_labeled_positions=[manual_labeled_positions1,manual_labeled_positions2],labels=True,v0=v0,R=R,manual=False,xticks=[11.6,35.02],title='Espace des vitesses',figsize=figsize)
    
    plot.add_vector(vector=(24.04-35.02+0.05,20.66-0.05),anchor=(v0,0),label=r"$\Delta v_v$",width=0.01*v0,color='C3')
    plot.add_vector(vector=(v0,0),anchor=(0,0),color='C0',label='$v_v$',width=0.01*v0)

    # scattering arc
    thetas=np.arange(0,np.pi,0.005)
    x=[35.02+(35.02-11.6)*np.cos(theta) for theta in thetas]
    y=[(35.02-11.6)*np.sin(theta) for theta in thetas]
    plt.plot(x,y,linestyle='dashed',linewidth=1.5,color='C3',alpha=0.7,zorder=2)
        
    plot.save('EV3b')
    