import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=9.4
cases=[("Base",.157),("A",.161),("B 80°",.212),("A++",.204),("A+",.2436),("B 50°",.297),("C",.346)]
fig,ax=plt.subplots(figsize=(11,5.2))
V,T="#4C7FA8","#6B4E9B"
for i,(n,st) in enumerate(cases):
    u=lambda f:f*D/st
    ax.barh(i+0.17,u(.23)-u(.15),left=u(.15),height=0.3,color=V,alpha=.28)
    ax.plot([u(.19)*0.9,u(.19)*1.1],[i+0.17]*2,color=V,lw=3)
    ax.plot(u(.19),i+0.17,"o",color=V,ms=8)
    ax.plot([u(.38)*0.9,u(.38)*1.1],[i-0.17]*2,color=T,lw=3)
    ax.plot(u(.38),i-0.17,"s",color=T,ms=8)
    ax.text(u(.38)*0.9-0.4,i-0.17,f"{u(.38):.1f}",va="center",ha="right",fontsize=9,color=T)
    ax.text(u(.23)+0.4,i+0.17,f"{u(.19):.1f}",va="center",fontsize=9,color=V)
ax.axvline(25,color="#A32D2D",ls="--",lw=2)
ax.text(25.4,-0.75,"design U = 25 m/s",color="#A32D2D",fontsize=9.5,va="center")
ax.set_yticks(range(len(cases)));ax.set_yticklabels([f"{c[0]}\nf$_s$ {c[1]*25/D:.2f} Hz" for c in cases],fontsize=9);ax.set_ylabel("Case and shedding frequency f$_s$ at 25 m/s");ax.set_ylim(len(cases)-0.4,-1.1)
ax.set_xlim(0,32);ax.set_xlabel("Wind speed U (m/s)")
ax.set_title("Wind speed at which each case reaches resonance (shedding frequency = natural frequency)",loc="left",fontsize=11.5)
for s in("top","right"):ax.spines[s].set_visible(False)
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
ax.legend(handles=[Line2D([],[],color=V,marker="o",lw=3,label="1st vertical, 0.19 Hz (±10% lock-in)"),
 Patch(color=V,alpha=.28,label="1st vertical range 0.15–0.23 Hz"),
 Line2D([],[],color=T,marker="s",lw=3,label="1st torsion, 0.38 Hz (±10% lock-in), assumed")],loc="upper center",bbox_to_anchor=(0.5,-0.13),ncol=3,frameon=False,fontsize=8.5)
fig.text(0.01,-0.07,"U_cr = f·D/St, D = 9.4 m, St constant with U. C+ (no stable shedding), G (steady) and E (no results) not shown.",fontsize=8.5)
fig.savefig("Resonance_Ucr_Chart.png",dpi=200,bbox_inches="tight")
