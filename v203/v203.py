
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
def lin_func(x, a, b):
    return a * x + b

R = 8.314462618          
NA = 6.02214076e23       
e_charge = 1.602176634e-19
a_vdw = 0.9         
dT_C = 0.5      
dp2_bar = 0.5    

T1_C = np.arange(22, 101, dtype=float)
p1_mbar = np.array([
    37, 37, 41, 44, 47, 49, 53, 57, 59, 62, 66, 69, 73, 76, 78, 80,
    85, 87, 90, 93, 97, 101, 104, 108, 111, 116, 120, 126, 131, 138,
    146, 152, 157, 164, 171, 179, 186, 192, 200, 210, 218, 228, 236,
    249, 262, 272, 286, 299, 313, 325, 334, 354, 367, 392, 402, 417,
    434, 454, 476, 492, 514, 532, 549, 571, 590, 611, 629, 651, 666,
    687, 707, 736, 757, 778, 811, 827, 849, 854, 862
], dtype=float)

T1_K = T1_C + 273.15
x1 = 1.0 / T1_K
y1 = np.log(p1_mbar)  
popt1, pcov1 = curve_fit(lin_func, x1, y1)
fit1 = lin_func(x1, *popt1)
plt.figure(figsize=(8, 6))
print("Fit parameters (a, b):", popt1)
perr1 = np.sqrt(np.diag(pcov1))
print("Ungenauigkeit (a):", perr1[0])
print("Ungenauigkeit (b):", perr1[1])
error_of_R = 0.5 * dT_C / (T1_K**2)
plt.errorbar(x1, y1, xerr=error_of_R, fmt = '.', label='Messwerte', color='blue')
plt.plot(x1, fit1, label='Lineare Regression', color='red')
plt.xlabel('1/T [1/K]')
plt.ylabel('ln(p) [ln(mbar)]')
plt.title('Dampfdruckkurve von Wasser')
plt.legend()
plt.grid()
plt.savefig('dampfdruckkurve_1bar.png')

T2_C = np.array([113, 126, 138, 146, 153, 158, 163, 168, 173, 177,
                 180, 184, 187, 189, 190], dtype=float)
p2_bar = np.arange(1, 16, dtype=float)
T2_K = T2_C + 273.15
p2_Pa = p2_bar * 1e5 
def cubic_func(T, a, b, c, d):
    return a * T**3 + b * T**2 + c * T + d
popt2, pcov2 = curve_fit(cubic_func, T2_K, p2_Pa)
fit2 = cubic_func(T2_K, *popt2)
plt.figure(figsize=(8, 6))
print("Fit parameters (a, b, c, d):", popt2)
perr2 = np.sqrt(np.diag(pcov2))
print("Ungenauigkeit (a, b, c, d):", perr2)
plt.errorbar(T2_K, p2_Pa, xerr=dT_C, yerr=dp2_bar*1e5, fmt='.', label='Messwerte', color='blue')
plt.plot(T2_K, fit2, label='Kubische Regression', color='red')
plt.xlabel('T [K]')
plt.ylabel('p [Pa]')
plt.title('Dampfdruckkurve von Wasser (1-15 bar)')
plt.legend()
plt.grid()
plt.savefig('dampfdruckkurve_15bar.png')

p = p2_bar * 1e5       # Pa
T = T2_C + 273.15      # K
a, b, c, d = np.polyfit(T, p, 3)
dp_dT = 3*a*T**2 + 2*b*T + c

V_D = (R*T)/(2*p) + np.sqrt( (R*T/(2*p))**2 - a_vdw/p)
L = dp_dT * T * V_D
L_kJ = L / 1000
plt.figure(figsize=(8, 5))
plt.plot(
    T2_C,
    L_kJ,
    'o-',
    label='Berechnete Verdampfungswärme'
)
plt.xlabel(r'Temperatur $T$ ($^\circ$C)', fontsize=12)
plt.ylabel(r'Verdampfungswärme $L$ (kJ/mol)', fontsize=12)
plt.title('Verdampfungswärme von Wasser in Abhängigkeit der Temperatur')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('verdampfungswaerme.png', dpi=300)
