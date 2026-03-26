##################################################
# import package
import numpy as np
import matplotlib.pyplot as plt
#import datetime
#import math as m
#from scipy.integrate import ode
import spiceypy as spice

from python_tools import spice_tools as st
from python_tools import velocity_space_plot as vsp
from python_tools import planetary_data as pd
from python_tools import tools as t

##################################################

AU2km=1.4959787e8 # AU to km

figsize=(10,10)

# reference frame of data
FRAME='J2000'

# observer of planetary bodies
OBSERVER='SUN'

# date of launch
date_ref='2018-Aug-12 08:17:00.0000 TDB'

spice.furnsh('../AG - 2/data/spice_data/latest_leapseconds.tls')

date_1=spice.str2et(date_ref)

date_2=date_1+450*3600*24
date_3=date_1+647*3600*24
date_4=date_1+871*3600*24
date_5=date_1+1110*3600*24
date_6=date_1+1785*3600*24
date_7=date_1+2226*3600*24

times=[date_1,date_2,date_3,date_4,date_5,date_6,date_7]

if __name__=='__main__' :   
    
    # load metakernel for solar system ephemeris
    spice.furnsh('../AG - 2/data/spice_data/psp_kernel_1.tm')      

    # ephemeris of PSP
    psp_states=st.get_ephemeris_data('SOLAR PROBE PLUS',times,"ECLIPJ2000",OBSERVER)
    
    v0=np.sqrt(pd.venus['mu']/(pd.venus['a']*AU2km))
            
    psp_v_r=[abs(np.dot(psp_states[i,:3],psp_states[i,3:])/t.norm(psp_states[i,:3])) for i in range(len(times))]
    psp_v_phi=[t.norm(np.cross(psp_states[i,:3],psp_states[i,3:])/t.norm(psp_states[i,:3])) for i in range(len(times))]
    
    psp_v_r_rel=psp_v_r/v0
    psp_v_phi_rel=psp_v_phi/v0
    
    plot=vsp.velocity_space()
    