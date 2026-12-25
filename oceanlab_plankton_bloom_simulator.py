import math
def deriv(state,t):
    n,p,z=state
    light=0.7+0.5*math.sin(2*math.pi*(t-80)/365)  # spring peak
    growth=1.1*light*n/(n+0.5)*p; grazing=0.55*p/(p+0.4)*z
    return (-growth+0.25*z+0.02*(8-n), growth-grazing-0.08*p, 0.65*grazing-0.18*z)
def rk4(s,t,dt):
    k1=deriv(s,t); k2=deriv([s[i]+dt/2*k1[i] for i in range(3)],t+dt/2)
    k3=deriv([s[i]+dt/2*k2[i] for i in range(3)],t+dt/2); k4=deriv([s[i]+dt*k3[i] for i in range(3)],t+dt)
    return [max(0.0,s[i]+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])) for i in range(3)]
if __name__=="__main__":
    s=[8.0,0.3,0.1]; peak=(0,0)
    for day in range(366):
        if day%30==0: print(f"Day {day:3d} N={s[0]:.2f} P={s[1]:.2f} Z={s[2]:.2f} chl~{s[1]*2.4:.1f} mg/m3")
        if s[1]>peak[1]: peak=(day,s[1])
        s=rk4(s,day,1.0)
    print(f"Peak phytoplankton {peak[1]:.2f} on day {peak[0]}")
