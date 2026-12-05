#!/usr/bin/env python3
"""Medical calculators from the command line. Works anywhere Python 3 runs.
Examples:
  python medcalc.py bsa 70 175
  python medcalc.py crcl 60 80 1.0 m
  python medcalc.py calvert 5 100
  python medcalc.py egfr 60 1.0 m
  python medcalc.py bmi 70 175
"""
import sys, math
def bsa(w,h): return {"Mosteller":math.sqrt(h*w/3600),"DuBois":0.007184*w**0.425*h**0.725}
def crcl(age,w,scr,sex): return (140-age)*w/(72*scr)*(0.85 if sex=='f' else 1)
def egfr(age,scr,sex):
    f=sex=='f';k=0.7 if f else 0.9;a=-0.241 if f else -0.302
    return 142*min(scr/k,1)**a*max(scr/k,1)**-1.2*0.9938**age*(1.012 if f else 1)
def main(a):
    if not a: print(__doc__);return
    c,x=a[0],a[1:]
    if c=='bsa': print(bsa(float(x[0]),float(x[1])))
    elif c=='bmi': print(round(float(x[0])/(float(x[1])/100)**2,1))
    elif c=='crcl': print(round(crcl(float(x[0]),float(x[1]),float(x[2]),x[3]),0),'mL/min')
    elif c=='egfr': print(round(egfr(float(x[0]),float(x[1]),x[2]),0),'mL/min/1.73m2')
    elif c=='calvert': print(round(float(x[0])*(min(float(x[1]),125)+25)),'mg (GFR capped at 125)')
    else: print(__doc__)
main(sys.argv[1:])
