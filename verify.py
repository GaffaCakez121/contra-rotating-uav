from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_rotor():
    a=read('thrust.csv')
    print('Thrust gap (%)',200*abs(a[:,1]-a[:,2])/(a[:,1]+a[:,2]))
    b=np.loadtxt(root/'assets/studies/section-loads.csv',delimiter=',',skiprows=1)
    assert np.allclose(b[:,2]-b[:,1],b[:,3],atol=2e-6)

if __name__=='__main__':
    check_rotor()
