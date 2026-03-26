
import numpy as np
from matplotlib import pyplot as plt
import matplotlib
plt.style.use('default')

AU2km=1.4959787e8 # AU to km

v0=35.02 # Venus [km.s-1]
R=0.723 # Venus [km]

delta_v=23.43 # Venus [km.s-1]

figsize=(7,3)

fig, ax = plt.subplots(figsize=figsize)

def v_theta(alpha):
    return v0+np.cos(alpha)*delta_v

def v_r(alpha):
    return np.sin(alpha)*delta_v

def v(alpha):
    return np.sqrt(v_theta(alpha)**2+v_r(alpha)**2)

def epsilon(alpha):
    epsilon2=1+((v(alpha)/v0)**2-2)*(v_theta(alpha)/v0)**2
    return np.sqrt(epsilon2)

def a(alpha):
    a=R*(2-(v(alpha)/v0)**2)**(-1)
    return a

def theta(alpha):
    costheta=(a(alpha)*(1-epsilon(alpha)**2)/R-1)/epsilon(alpha)
    return np.arccos(costheta)

def E(alpha):
    E=2*np.arctan(np.sqrt((1-epsilon(alpha))/(1+epsilon(alpha)))*np.tan(theta(alpha)/2))
    return E

def f(m,n,alpha):
    Y=((R/a(alpha))**(3/2)*(np.pi*(m-1)+theta(alpha))-np.pi*(n-1))%(2*np.pi)
    y=(E(alpha)-epsilon(alpha)*np.sin(E(alpha)))/Y
    return y

# def g(alpha,n=1):
#     Y=((R/a(alpha))**(3/2)*(2*np.pi*(n-1)+2*theta(alpha)))%(2*np.pi)
#     y=(E(alpha)-epsilon(alpha)*np.sin(E(alpha)))/Y
#     return y

alphas=np.arange(90,180,0.05)
ys1=[f(1,1,alpha*np.pi/180) for alpha in alphas]
ys2=[f(1,2,alpha*np.pi/180) for alpha in alphas]
ys3=[f(2,1,alpha*np.pi/180) for alpha in alphas]
ys4=[f(2,2,alpha*np.pi/180) for alpha in alphas]

ys1[1118]=np.nan
ys2[552]=np.nan
ys3[475]=np.nan
ys3[1070]=np.nan
ys4[156]=np.nan
ys4[759]=np.nan
ys4[1532]=np.nan

zs=len(alphas)*[1]

plt.plot(alphas,ys1,label='$1:2n-1$',linewidth=1.2)
plt.plot(alphas,ys2,label='$1:2n$',linewidth=1.2)
plt.plot(alphas,ys3,label='$2:2n-1$',linewidth=1.2)
plt.plot(alphas,ys4,label='$2:2n$',linewidth=1.2)
# plt.plot(alphas,ys5,label='5')

plt.legend(fontsize=8)

plt.plot(alphas,zs,color='black',linestyle='dashed',linewidth=1)

plt.yscale('log')

plt.grid(axis='x',linewidth=0.7)
ax.set_xlabel(r'$\alpha (m:n)$ [deg]',fontsize=8)
ax.set_ylabel(r'$f_{m,n}(\alpha)$',fontsize=8)

plt.yticks(fontsize=6)
plt.xticks([90,101.7,119.3,131.3,136.2,159.7,180],['90','101.7\n$(2:2)$','119.3\n$(2:3)$','131.3   \n$(1:2)$','  136.2\n$(2:4)$','159.7\n$(2:5)$','180'],fontsize=6)

plt.show()

matplotlib.use("pgf")
matplotlib.rcParams.update({
"pgf.texsystem": "pdflatex",
'font.family': 'serif',
'text.usetex': True,
'pgf.rcfonts': False,
})
fig.savefig('../LateX/figures/non-resonant orbits_b.pgf',dpi=1000,bbox_inches='tight')
