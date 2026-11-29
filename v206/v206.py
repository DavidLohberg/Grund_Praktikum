import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Messwerte
t = np.array([
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    11, 12, 13, 14, 15, 16, 17, 18, 19, 20
])

T1 = np.array([
    21.0, 21.8, 22.6, 23.7, 25.1, 26.7, 28.3,
    30.0, 31.7, 33.2, 34.7, 36.2, 37.7, 39.1,
    40.5, 42.0, 43.2, 44.4, 45.6, 46.7, 47.7
])

T2 = np.array([
    21.0, 21.0, 21.0, 20.3, 19.0, 17.5, 15.9,
    14.2, 12.6, 11.0, 9.5, 8.2, 6.8, 5.6,
    4.6, 3.7, 3.0, 2.4, 1.9, 1.4, 1.0
])
pa = np.array([
    5.00, 2.50, 2.80, 2.90, 3.00, 3.20, 3.20,
    3.20, 3.20, 3.20, 3.20, 3.20, 3.20, 3.20,
    3.20, 3.20, 3.20, 3.25, 3.20, 3.20, 3.20
])

pb = np.array([
    5.10, 7.00, 7.20, 7.50, 8.00, 8.40, 8.80,
    9.10, 9.40, 9.80, 10.10, 10.50, 10.80,
    11.10, 11.50, 11.60, 12.00, 12.20, 12.50,
    12.80, 13.00
])
T_a = np.array([

])
T_b = np.array([

])
# Temperaturenplot
fig, ax = plt.subplots()

ax.plot(t, T1, 'o-', color='red',
        label=r'$T_1$')

ax.plot(t, T2, 's-', color='blue',
        label=r'$T_2$')

# Achsenbeschriftungen
ax.set_xlabel(r'Zeit $t$ in min')
ax.set_ylabel(r'Temperatur $T$ in °C')

# Achseneinstellungen
ax.set_xticks(np.arange(0, 21, 1))

plt.grid(True)
plt.legend(loc = 'upper left')
plt.savefig ('Temperaturverlauf.pdf')
plt.show

def func_W(t, A, B, alpha, C):
    return A * t**alpha / (1 + B * t**alpha) + C

def func_K(t, A, B, alpha):
    return A / (1 + B * t**alpha)

popt_W, pcov_W = curve_fit(func_W, t, T1, p0 = (0.5, 0.01, 1.5, 21),bounds=([0, 0, 1, -np.inf],[np.inf, np.inf, 2, np.inf]))
popt_K, pcov_K = curve_fit(func_K, t, T2, p0 = (21, 0.001, 3))

# Unsicherheiten der Fitparameter berechnen
perr_W = np.sqrt(np.diag(pcov_W))
perr_K = np.sqrt(np.diag(pcov_K))

# Ausgabe W
print("Fitparameter W:")
for name, value, error in zip(
    ["A", "B", "alpha", "C"], popt_W, perr_W
):
    print(f"{name} = {value:.6f} +/- {error:.6f}")

# Ausgabe K
print("\nFitparameter K:")
for name, value, error in zip(
    ["A", "B", "alpha"], popt_K, perr_K
):
    print(f"{name} = {value:.6f} +/- {error:.6f}")
t_fit = np.linspace(0, 20, 500)

W_fit = func_W(t_fit, *popt_W)
K_fit = func_K(t_fit, *popt_K)


# Darstellung
plt.figure(figsize=(10, 6))

# Messwerte
plt.scatter(t, T1, color="blue", marker="o", label="Messwerte T1")
plt.scatter(t, T2, color="green", marker="o", label="Messwerte T2")

# Fitkurven
plt.plot(t_fit, W_fit, color="red", linewidth=2, label="Fit T_W(t)")
plt.plot(t_fit, K_fit, color="orange", linewidth=2, label="Fit T_K(t)")

# Beschriftung
plt.xlabel("Zeit t in min")
plt.ylabel("Temperatur T in °C")
plt.title("Messwerte und nichtlineare Fits")
plt.legend()
plt.grid(True)

plt.savefig ('Fitfunktionen.pdf')
plt.show()



# Celsius -> Kelvin
Ta_K = T_a + 273.15
Tb_K = T_b + 273.15

# Minute 0 ausschließen
Ta_K = Ta_K[1:]
Tb_K = Tb_K[1:]
pa = pa[1:]
pb = pb[1:]

# Zusammenführung der beiden Zweige (Näherung)
T = np.concatenate((Tb_K, Ta_K))
p = np.concatenate((pa, pb))

# Linearisierung
x = 1 / T
y = np.log(p / 1.0)  # p in bar; Referenzdruck 1 bar

# Linearer Fit: y = a*x + b
a, b, cov = np.polyfit(x, y, 1)

sigma_a = np.sqrt(cov[0, 0])
sigma_b = np.sqrt(cov[1, 1])

# Verdampfungswärme
R = 8.314  # J/(mol K)
L = -a * R

# Molmasse von Dichlordifluormethan
M = 0.12091  # kg/mol

# Verdampfungswärme pro Masse
L_m = L / M  # J/kg

print("a =", a, "+/-", sigma_a)
print("b =", b, "+/-", sigma_b)
print("L =", L, "J/mol")
print("L_m =", L_m, "J/kg")

# Plot
plt.scatter(x, y, label="Messwerte")
plt.plot(x, a*x + b, label="Dampfdruckkurve")

plt.xlabel(r"$1/T$ in $1/K$")
plt.ylabel(r"$\ln(p/(1\,\mathrm{bar}))$")
plt.grid()
plt.legend()

plt.savefig ('Dampfdruckkurve.pdf')
plt.show()