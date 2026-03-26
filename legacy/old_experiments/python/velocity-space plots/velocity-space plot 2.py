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

v0=29.8 # Terre [km.s-1]
R=1 # Terre [UA]
  
labeled_levels1=[0.046,0.207,0.72]
labeled_levels2=[1.01]

manual_labeled_positions1=[(9.07,44.32),(19.53,42.44),(41.22,29.94)]
manual_labeled_positions2=[(4.15,4.13)]

if __name__=='__main__' :   
    
    plot=vsp.velocity_space(labeled_levels=[labeled_levels1,labeled_levels2],manual_labeled_positions=[manual_labeled_positions1,manual_labeled_positions2],labels=True,v0=v0,R=R,manual=False,xticks=[8.8,17.0,29.8],title='Espace des vitesses',figsize=figsize)
    
    plot.add_vector(vector=(17.47-v0,3.40),anchor=(v0,0),label=r"$\Delta v_t$",width=0.01*v0,color='C3')
    plot.add_vector(vector=(v0,0),anchor=(0,0),color='C0',label='$v_t$',width=0.01*v0)

    # scattering arc
    thetas=np.arange(0,np.pi,0.005)
    x=[v0+(v0-17)*np.cos(theta) for theta in thetas]
    y=[(v0-17)*np.sin(theta) for theta in thetas]
    plt.plot(x,y,linestyle='dashed',linewidth=1.5,color='C3',alpha=0.7,zorder=2)
        
    plot.save('EV2b')
    