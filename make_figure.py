import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
d1=np.sqrt(2/np.pi); d2=np.sqrt(4/np.pi)
x=np.linspace(-4,4,1601)
fig,ax=plt.subplots(figsize=(5.2,3.4),dpi=200)
ax.plot(x,np.abs(x),'k--',lw=1,label='|x|')
ax.plot(x,x*np.tanh(x/d1),color='#c0392b',lw=2,label='g, width 0.798')
ax.plot(x,x*np.tanh(x/d2),color='#2874a6',lw=2,label='g, width 1.128')
ax.set_xlabel('x'); ax.set_ylabel('value'); ax.set_xlim(-4,4); ax.set_ylim(0,4)
ax.legend(frameon=False,loc='upper center'); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig('fig1_g_curve.png')
xs=np.linspace(0,30,300001); print(max(xs-xs*np.tanh(xs)), 0.27846)
for dd in (d1,):
    print(dd, 3*np.tanh(3/dd), 1*np.tanh(1/dd))
print(np.exp(10),np.exp(20))
