import math
rho=1.23;D=9.4;U=25;m=5e4;z=0.005;k=0.3
Sc=4*math.pi*z*m/(rho*D**2)
print("Sc",round(Sc,1))
cases=[("Base",0.363,0.136,0.238),("B 80",0.570,0.2142,0.2412),("B 50",0.790,0.2972,0.1002),("A+",0.648,0.2436,0.1761)]
for n,f,St,cl in cases:
    St=f*D/U if n!="Base" else 0.136
    fs=St*U/D
    row=[n,round(fs,3),round(St,3),cl]
    ucr=[round(fn*D/St,1) for fn in (0.15,0.19,0.23)]
    uct=round(0.38*D/St,1)
    yr=k*cl/(4*math.pi*Sc*St**2)*D
    yp=yr*math.sqrt(2)
    allow=0.04/0.19
    print(row,"Ucr_v",ucr,"Ucr_t",uct,"ratio fs/fv",[round(fs/fn,2) for fn in (0.15,0.19,0.23)],"fs/ft",round(fs/0.38,2),"y_rms",round(yr,4),"y_pk",round(yp,3),"y_pk/allow",round(yp/allow,2),"a_pk(0.19)",round((2*math.pi*0.19)**2*yp,3),"zeta for allow",round(z*yp/allow,5))
print("allow 0.04/f:",[round(0.04/f,3) for f in (0.15,0.19,0.23)])
# A++ minimal St
cl=0.1339;ypk_allow=0.04/0.19;yr_allow=ypk_allow/math.sqrt(2)
St_min=math.sqrt(k*cl*D/(4*math.pi*Sc*yr_allow));print("A++ St_min",round(St_min,3))
