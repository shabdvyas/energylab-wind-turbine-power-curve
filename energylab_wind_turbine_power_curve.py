import math
def power_kw(v,rated=1500,cut_in=3,rated_v=12,cut_out=25,rho=1.225):
    if v<cut_in or v>=cut_out: return 0.0
    if v>=rated_v: return rated
    return rated*((v**3-cut_in**3)/(rated_v**3-cut_in**3))*(rho/1.225)
def annual(mean_v,k=2.0):
    c=mean_v/math.gamma(1+1/k); energy=0
    for i in range(1,300):
        v=i*0.1; pdf=(k/c)*(v/c)**(k-1)*math.exp(-(v/c)**k)
        energy+=power_kw(v)*pdf*0.1*8760
    return energy/1000  # MWh
def main():
    for v in (2,5,8,10,12,18,26):
        print(f"wind {v:2d} m/s -> {power_kw(v):7.1f} kW")
    for mean in (5.5,6.5,7.5):
        mwh=annual(mean); print(f"mean wind {mean} m/s -> {mwh:.0f} MWh/year, capacity factor {mwh*1000/(1500*8760)*100:.1f}%")
if __name__=="__main__": main()
