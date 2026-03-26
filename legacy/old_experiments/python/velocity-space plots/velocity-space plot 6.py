##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
import math as m
#from scipy.integrate import ode
import spiceypy as spice
from matplotlib.lines import Line2D
from matplotlib.patches import Arc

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

figsize=(4,4)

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

    # scattering arc
    theta=np.arange(0,np.pi,0.005)
    x=[35.02+(35.02-11.6)*np.cos(theta) for theta in theta]
    y=[(35.02-11.6)*np.sin(theta) for theta in theta]
    plt.plot(x,y,linestyle='dashed',linewidth=1.5,color='C3',alpha=0.7,zorder=2)
    
    # plt.plot([v0,21.77],[0,19.38],color='C3',alpha=0.7,zorder=3,linewidth=1)
    # plt.plot([v0,16.87],[0,14.87],color='C3',alpha=0.7,zorder=3,linewidth=1)
    # plt.plot([v0,13.86],[0,10.08],color='C3',alpha=0.7,zorder=3,linewidth=1)
    # plt.plot([v0,12.46],[0,6.31],color='C3',alpha=0.7,zorder=3,linewidth=1)
    plt.plot([v0,v0+delta_v*np.cos(131.3*np.pi/180)],[0,delta_v*np.sin(131.3*np.pi/180)],color='C3',alpha=0.7,zorder=3,linewidth=2*int(figsize[0])/10,linestyle='dotted')    
    plt.plot([v0,v0+delta_v*np.cos(159.7*np.pi/180)],[0,delta_v*np.sin(159.7*np.pi/180)],color='C3',alpha=0.7,zorder=3,linewidth=2*int(figsize[0])/10,linestyle='dotted')    
    plt.plot([v0,v0+delta_v*np.cos(148.4*np.pi/180)],[0,delta_v*np.sin(148.4*np.pi/180)],color='C3',alpha=0.7,zorder=3,linewidth=2*int(figsize[0])/10,linestyle='dotted')    
    
    arc1=Arc((v0,0),6,6,theta1=0,theta2=159.7,color='C3',alpha=0.7,zorder=3,linewidth=2*int(figsize[0])/10,linestyle='dotted')
    plot.ax.add_patch(arc1)
    plt.annotate(r'$2\!:\!5$',(v0+3,1),fontsize=6,color='C3')
    arc2=Arc((v0,0),14,14,theta1=0,theta2=148.4,color='C3',alpha=0.7,zorder=3,linewidth=2*int(figsize[0])/10,linestyle='dotted')
    plot.ax.add_patch(arc2)
    plt.annotate('$2\!:\!3$',(v0+7,1),fontsize=6,color='C3')
    arc3=Arc((v0,0),22,22,theta1=0,theta2=131.3,color='C3',alpha=0.7,zorder=3,linewidth=2*int(figsize[0])/10,linestyle='dotted')
    plot.ax.add_patch(arc3)
    plt.annotate('$1\!:\!2$',(v0+11,1),fontsize=6,color='C3')

    x=[24.05,21.77,19.59,16.89,15.05,13.89,13.05,12.44,11.74]
    y=[20.71,19.31,17.61,14.86,12.27,10.12,8.12,6.24,2.35]
    n=['a','b','c','d','e','f','g','h','i']

    plt.scatter(x,y,color='C0',s=20,marker='D',zorder=4)

    for i, txt in enumerate(n):
        plot.ax.annotate(txt, (x[i]+2*(x[i]-v0)/delta_v-0.5, y[i]+2*y[i]/delta_v),color='C0',fontsize=10)
    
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

    plt.annotate('$1\!:\!1$',(1,36),fontsize=6,color='C4')
    
    plt.annotate('$2\!:\!3$',(1,30),fontsize=6,color='C4')    
    
    plt.annotate('$1\!:\!2$',(1,23.2),fontsize=6,color='C4')    
    
    plt.annotate('$3\!:\!7$',(1,17.7),fontsize=6,color='C4')
    
    plt.annotate('$2\!:\!5$',(1,14.5),fontsize=6,color='C4')

    orange = Line2D([0],[0],color='orange',linestyle='-',linewidth=1.5*int(figsize[0])/8)
    green= Line2D([0],[0],color='green',linestyle='-.',linewidth=1.5*int(figsize[0])/8)
    violet=Line2D([0],[0],color='C4',linestyle='dotted',linewidth=1.5*int(figsize[0])/8)
    red=Line2D([0],[0],color='C3',linestyle='dotted',linewidth=1.5*int(figsize[0])/8)

    plt.legend([orange,green,violet,red],['$r_p$ [UA]','$r_a$ [UA]','$v_{m,n}$',r'$\alpha_{m,n}$'],fontsize=int(figsize[0]*2))
    
    plot.save('EV6')
    