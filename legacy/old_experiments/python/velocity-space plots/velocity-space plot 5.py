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
delta_v=23.4 # Venus [km.s-1]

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
    
    # plot.add_vector((v0,0),color='blue',label='$v_e$',width=0.01*v0)

    plot.add_vector(vector=(24.04-35.02+0.05,20.66-0.05),anchor=(v0,0),label=r"$\Delta v_v$",color='C3',width=0.01*v0)
    
    # scattering arc
    theta=np.arange(0,np.pi,0.005)
    x=[35.02+(35.02-11.6)*np.cos(theta) for theta in theta]
    y=[(35.02-11.6)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dashed',linewidth=1.5,color='C3',alpha=0.7,zorder=2)
            
    plt.scatter([21.77,16.87,13.86,12.46],[19.38,14.87,10.08,6.31],color='C0',s=20,marker='D',zorder=4)
    
    def f(x):
        return v0*np.sqrt(2-x**(-2/3))
    
    #3/7
    a=3/7
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4')
    
    #1/2
    a=1/2
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4')

    #2/3
    a=2/3
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4')

    #1
    a=1
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4')

    #2/5
    a=2/5
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4')

    #4/7
    a=4/7
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4',alpha=1/4)

    #4/9
    a=4/9
    x=[f(a)*np.cos(theta) for theta in theta]
    y=[f(a)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dotted',linewidth=2*int(figsize[0])/10,color='C4',alpha=1/4)

    
    plt.annotate('$1\!:\!1$',(1,36),fontsize=6,color='C4')
    
    plt.annotate('$2\!:\!3$',(1,30),fontsize=6,color='C4')
    
    plt.annotate('$1\!:\!2$',(1,23.2),fontsize=6,color='C4')
    
    plt.annotate('$3\!:\!7$',(1,17.7),fontsize=6,color='C4')

    plt.annotate('$2\!:\!5$',(1,14.5),fontsize=6,color='C4')

    plt.annotate('$4\!:\!7$',(1,26.68),fontsize=6,color='C4',alpha=1/2)

    plt.annotate('$4\!:\!9$',(1,19.45),fontsize=6,color='C4',alpha=1/2)

    orange = Line2D([0],[0],color='orange',linestyle='-',linewidth=1.5*int(figsize[0])/8)
    green= Line2D([0],[0],color='green',linestyle='-.',linewidth=1.5*int(figsize[0])/8)
    violet=Line2D([0],[0],color='C4',linestyle='dotted',linewidth=1.5*int(figsize[0])/8)

    plt.legend([orange,green,violet],['$r_p$ [UA]','$r_a$ [UA]','$v_{m,n}$'],fontsize=int(figsize[0]*2))
    
    plot.save('EV5b')
    