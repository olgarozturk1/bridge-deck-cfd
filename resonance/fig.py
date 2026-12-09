import math, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=9.4;U=25;Sc=28.9;k=0.3;al=0.04/0.19
data=[("Base",0.157,0.460),("A",0.161,0.390),("B 80°",0.212,0.241),("A++",0.204,0.133),("A+",0.2436,0.1761),("B 50°",0.297,0.100),("C",0.346,0.101)]
rows=[]
for n,St,cl in data:
    f=St*U/D;yp=k*cl/(4*math.pi*Sc*St**2)*D*2**.5
    rows.append((n,f,St,cl,yp/al,0.19*D/St,0.38*D/St))
rows.sort(key=lambda r:-r[4])
fig,ax=plt.subplots(1,2,figsize=(12,5.2),gridspec_kw={'width_ratios':[1.05,1]})
a=ax[0]
names=[r[0] for r in rows]+["C+","G"]
vals=[r[4]*100 for r in rows]+[0,0]
cols=[("#C4571F" if v>=90 else "#E0A030" if v>=50 else "#4C7FA8") for v in vals]
y=range(len(names))
a.barh(list(y),vals,color=cols,height=0.62)
a.axvline(100,color="#A32D2D",lw=1.6,ls="--");a.text(102,-0.55,"limit 0.04/f$_v$",color="#A32D2D",fontsize=9,va="center")
for i,v in enumerate(vals):
    lab=f"{v:.0f}%" if i<len(rows) else ("no stable\nshedding (<6%)" if names[i]=="C+" else "no shedding")
    a.text((v-2) if v>90 else v+2,i,lab,va="center",ha=("right" if v>90 else "left"),color=("white" if v>90 else "black"),fontsize=9)
a.set_yticks(list(y));a.set_yticklabels([f"{r[0]}\n{r[1]:.2f} Hz" for r in rows]+["C+\n–","G\n–"],fontsize=9)
a.set_xlim(0,125);a.set_ylim(len(names)-0.4,-1.0);a.set_xlabel("Estimated peak lock-in amplitude, % of allowable amplitude");a.set_ylabel("Case and shedding frequency f$_s$ at 25 m/s")
a.set_title("Lock-in amplitude (f$_v$=0.19 Hz, ζ=0.5%)",fontsize=11,loc="left")
for s in("top","right"):a.spines[s].set_visible(False)
b=ax[1]
b.axhspan(0.15,0.23,color="#9DB8D2",alpha=0.55,lw=0);b.text(len(rows)+0.55,0.19,"1st vertical mode 0.15–0.23 Hz",va="center",ha="right",fontsize=9,color="#274566")
b.axhline(0.38,color="#6B4E9B",lw=1.6);b.text(len(rows)+0.55,0.36,"1st torsion 0.38 Hz (assumed)",fontsize=9,color="#6B4E9B",va="top",ha="right")
fr=sorted(rows,key=lambda r:r[1])
for i,r in enumerate(fr):
    col="#C4571F" if r[4]>=0.9 else "#E0A030" if r[4]>=0.5 else "#4C7FA8"
    b.plot(i+1,r[1],"o",color=col,ms=9);b.text(i+1,r[1]+0.03,f"{r[1]:.2f}",ha="center",fontsize=8.5)
b.set_xticks(range(1,len(fr)+1));b.set_xticklabels([r[0] for r in fr],fontsize=9)
b.set_xlim(0,len(fr)+0.6);b.set_ylim(0,1.05);b.set_ylabel("Frequency (Hz)")
b.set_title("Shedding frequency at 25 m/s vs structural frequencies",fontsize=11,loc="left")
for s in("top","right"):b.spines[s].set_visible(False)
fig.suptitle("Resonance check: no case near the vertical mode at 25 m/s; base case and A close to the amplitude limit",fontsize=12,x=0.01,ha="left")
fig.tight_layout(rect=[0,0,1,0.95]);fig.savefig("Resonance_Chart.png",dpi=200)
# table figure
hdr=["Case","f_s (Hz)","St","C'L rms","U_cr vert.\n(f_v=0.19), m/s","U_cr torsion\n(0.38 Hz), m/s","Peak amp. /\nallowable","Verdict"]
tb=[]
for r in sorted(rows,key=lambda r:-r[4]):
    v="Marginal" if r[4]>=0.9 else "Watch" if r[4]>=0.5 else "OK"
    tb.append([r[0],f"{r[1]:.2f}",f"{r[2]:.3f}",f"{r[3]:.3f}",f"{r[5]:.1f}",f"{r[6]:.1f}",f"{r[4]*100:.0f}%",v])
tb+=[["C+","–","–","0.025","–","–","<6%","OK"],["G","none","–","0.0003","–","–","≈0","OK"],["E","no results yet","","","","","","n/a"]]
fig2,ax2=plt.subplots(figsize=(11,4.6));ax2.axis("off")
t=ax2.table(cellText=tb,colLabels=hdr,loc="center",cellLoc="center")
t.auto_set_font_size(False);t.set_fontsize(9.5);t.scale(1,1.6)
for (i,j),c in t.get_celld().items():
    c.set_edgecolor("#CCCCCC")
    if i==0:c.set_facecolor("#EEEEEE");c.set_text_props(weight="bold")
    elif j==7:
        txt=tb[i-1][7];c.set_facecolor({"Marginal":"#F2C9B3","Watch":"#F7E3B0","OK":"#D5E4F0"}.get(txt,"#FFFFFF"))
fig2.suptitle("Resonance summary (assumed f_v = 0.19 Hz, f_t = 0.38 Hz, ζ = 0.5%, m = 5×10⁴ kg/m, U = 25 m/s)",fontsize=11,x=0.01,ha="left")
fig2.tight_layout();fig2.savefig("Resonance_Table.png",dpi=200)
for r in tb:print(r)
