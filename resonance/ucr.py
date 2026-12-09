import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D=9.4; U=25
cases=[("Base",.157),("A",.161),("B 80°",.212),("A++",.204),("A+",.2436),("B 50°",.297),("C",.346)]
rows=[]
for n,st in cases:
    u=lambda f:f*D/st
    rows.append([n,f"{st:.3f}",f"{u(.15):.1f} – {u(.23):.1f}",f"{u(.19):.1f}",f"{u(.38):.1f}",
                 f"{u(.38)/U*100:.0f}%"])
rows+= [["C+","–","no stable shedding","–","–","–"],["G","–","no shedding","–","–","–"],["E","–","no results yet","–","–","–"]]
for r in rows: print(r)
hdr=["Case","St","U_cr vertical\n0.15–0.23 Hz (m/s)","U_cr vertical\n0.19 Hz (m/s)","U_cr torsion\n0.38 Hz (m/s)","Torsion U_cr\n/ 25 m/s"]
fig,ax=plt.subplots(figsize=(11,4.8));ax.axis("off")
t=ax.table(cellText=rows,colLabels=hdr,loc="center",cellLoc="center");t.auto_set_font_size(False);t.set_fontsize(10);t.scale(1,1.7)
for (r,c),cell in t.get_celld().items():
    cell.set_edgecolor("#cccccc")
    if r==0: cell.set_facecolor("#eeeeee");cell.set_text_props(weight="bold");cell.set_height(cell.get_height()*1.4)
    elif c==4 and rows[r-1][4]!="–" and float(rows[r-1][4])>=20: cell.set_facecolor("#F2C9B4")
ax.set_title("Wind speed at which vortex shedding matches each natural frequency: U_cr = f·D / St  (D = 9.4 m, design U = 25 m/s)",fontsize=10.5,loc="left")
fig.text(0.01,0.02,"Resonance (lock-in) starts near U_cr and spreads over roughly ±10–15% of it. St taken as constant with U. Orange: torsion U_cr within about 10% of 25 m/s.",fontsize=8.5)
fig.savefig("Resonance_Ucr_Table.png",dpi=200,bbox_inches="tight")
