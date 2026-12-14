import numpy as np
import matplotlib.pyplot as plt
import matplotlib 
matplotlib.use('pdf')
from scipy.optimize import curve_fit
from uncertainties import ufloat
Phi = np.array([
0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360
], dtype=float)

U_clear = np.array([
7.5, 7.25, 5.5, 1, -1.3, -4.5, -6.5, -6, -4.1, -0.5, 2.5, 5.75, 7.5
], dtype = float)

U_noise = np.array([
7.5, 7.25, 5.5, 0.9, -1.3, -4.5, -6.5, -6, -4.1, -0.5, 2.5, 5.75, 7.5
], dtype = float)

r = np.array([
5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140
], dtype = float)

U_out = np.array([
7, 7.5, 7.5, 8, 8, 8.5, 8.25, 8.25, 8, 8, 7.75, 7.5, 7, 6.5, 6, 6, 2.5, 1.5, 1, 0.5, 0.5, 0.5, 0.4, 0.25, 0.15, 0.1, 0, 0
], dtype = float)

def cos_func(phi, a, b):
    return a + b * np.cos(np.deg2rad(phi))

x1 = Phi
y1 = U_clear
y2 = U_noise

popt_1, pcov_1 = curve_fit(cos_func, x1, y1)
popt_2, pcov_2 = curve_fit(cos_func, x1, y2)



perr_1 = np.sqrt(np.diag(pcov_1))
perr_2 = np.sqrt(np.diag(pcov_2))
print("Fit parameters (a, b):", popt_1)
print("Ungenauigkeit (a):", perr_1[0])
print("Ungenauigkeit (b):", perr_1[1])
print("Fit parameters (a, b):", popt_2)
print("Ungenauigkeit (a):", perr_2[0])
print("Ungenauigkeit (b):", perr_2[1])

Phi_fit = np.linspace(0, 360, 500)
fit1 = cos_func(Phi_fit, *popt_1)
plt.figure(figsize=(8, 6))
plt.scatter(x1, y1, label="Messwerte")
plt.plot(Phi_fit, fit1, label='Cosinusfit', color='red')
plt.xlabel('Phi [°]')
plt.ylabel('U_clear [mV]')
plt.title('Cosinusfit ohne Störung')
plt.legend()
plt.grid(True)
plt.savefig('Cosinusfit_1.pdf')

fit2 = cos_func(Phi_fit, *popt_2)
plt.figure(figsize=(8, 6))
plt.scatter(x1, y2, label="Messwerte")
plt.plot(Phi_fit, fit2, label='Cosinusfit', color='red')
plt.xlabel('Phi [°]')
plt.ylabel('U_noise [mV]')
plt.title('Cosinusfit mit Störung')
plt.legend()
plt.grid(True)
plt.savefig('Cosinusfit_2.pdf')

def pot_func(r, a, b, n):
    return a*r**n +b

x2 = r[5:]
y3 = U_out[5:]

popt_3, pcov_3 = curve_fit(pot_func, x2, y3, p0=[100,1,-2], bounds=([-np.inf, -np.inf, -5], [np.inf, np.inf, 0]))
perr_3 = np.sqrt(np.diag(pcov_3))

print("Fit parameters (a, b, n):", popt_3)
print("Ungenauigkeit (a):", perr_3[0])
print("Ungenauigkeit (b):", perr_3[1])
print("Ungenauigkeit (n):", perr_3[2])

r_fit = np.linspace(10, 140, 500)
fit3 = pot_func(r_fit, *popt_3)

plt.figure(figsize=(8, 6))
plt.scatter(x2, y3, label="Messwerte")
plt.plot(r_fit, fit3, label='Fit', color='red')
plt.xlabel('r [cm]')
plt.ylabel('U_out [mV]')
plt.title('Intensitätsfit')
plt.legend()
plt.grid(True)
plt.savefig('Intensität.pdf')

a = ufloat(48.223, 11.6)
b = ufloat(-3.514, 1.721)
n = ufloat(-0.563, 0.148)
r = ((-b)/a)**(1/n)
print(r)
print(r.nominal_value)
print(r.std_dev)