
from sys import path
path.append('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\python_tools')
from OrbitPropagator import OrbitPropagator as OP
from OrbitPropagator import null_perts
import tools as t
import planetary_data as pd

# time parameters
tspan=3600*24*5.0
dt=100.0

# central body
cb=pd.earth

if __name__ == '__main__':
    # define perts
    perts=null_perts()
    
    # ISS with J2
    perts['J2']=True
    op0=OP(t.tle2coes('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\python_tools\\ISS_TLE.txt'),tspan,dt,coes=True,perts=perts)
    
    # ISS without J2
    op1=OP(t.tle2coes('C:\\Users\\lucas\\OneDrive\\Documents\\Louis-le-Grand\\TIPE\\TIPE - Gravitational Assists\\python_tools\\ISS_TLE.txt'),tspan,dt,coes=True)
    
    # plotting
    t.plot_orbits([op0.rs,op1.rs],labels=['ISS with J2','ISS without J2'],show_plot=True,title='OP_test_J2')
    
    # COEs Control Room
    op1.calculate_coes(deg=True)
    op1.plot_coes(show_plot=True,hours=True)