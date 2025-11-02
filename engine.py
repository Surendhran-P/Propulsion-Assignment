from dataclasses import dataclass

'''
---- Order of inputs and outputs ----
    
   Inputs -> [Mach number, Temperature (K), Pressure (Pa), Isentropic efficiency, Pressure ratio, Temperature ratio, Adiabatic efficiency]
   Outputs -> [Total Temperature at station (K), Total Pressure at station (Pa)]

'''

# ---- Constants ----
GAMMA_C  = 1.4   # Ratio of specific heats for air
GAMMA_H  = 1.33  # Ratio of specific heats for combustion gases
R        = 287   # Specific gas constant for air in J/(kg·K)
CP_C     = 1004  # Specific heat at constant pressure for air in J/(kg·K)
CP_H     = 1150  # Specific heat at constant pressure for combustion gases in J/(kg·K)

# ---- Input Conditions ----
M0 = 0.85       # Freestream Mach number
T0 = 228        # Freestream temperature in K
P0 = 10000      # Freestream pressure in Pa
QR = 43e6       # Heat release from fuel in J/kg
tau_lambda = 6  # Fuel-to-air temperature ratio
f = 0.02        # Fuel-to-air ratio

@dataclass
class Station:
    eta: float = None  # Isentropic efficiency
    pi: float = None   # Pressure ratio
    tau: float = None  # Temperature ratio
    e: float = None   # Adiabatic efficiency

Freestream = Station()
Inlet = Station()
Compressor = Station()
Burner = Station()
Turbine = Station()
Nozzle = Station()

def freestream (M0, T0, P0):
    """Calculate freestream total temperature and pressure given Mach number, temperature, and pressure."""
    Tt0 = T0 * (1 + (GAMMA_C - 1) / 2 * M0**2)
    Pt0 = P0 * (1 + (GAMMA_C - 1) / 2 * M0**2)**(GAMMA_C / (GAMMA_C - 1))

    tau_r = Tt0 / T0
    pi_r = Pt0 / P0

    Freestream.tau = tau_r
    Freestream.pi = pi_r

    return Tt0, Pt0


def inlet (M0, Tt0, Pt0, eta_d=None, pi_d=None):
    """Calculate inlet conditions given freestream Mach number, temperature, and pressure."""

    # Inlet parameters
    if pi_d is None:
        pi_d = ((1 + eta_d * ((GAMMA_C-1)/2) * M0)**(GAMMA_C / (GAMMA_C - 1)))/Inlet.pi

    Tt2 = Tt0  #Adiabatic inlet
    Pt2 = Pt0 * pi_d

    Inlet.eta = eta_d
    Inlet.pi = pi_d

    return Tt2, Pt2

def compressor (Tt2, Pt2, eta_c=None, pi_c=None, tau_c=None, e_c=None):
    """Calculate compressor outlet conditions given inlet total temperature and pressure, pressure ratio, and efficiency."""
    
    if e_c is not None:
        if tau_c is None:
            tau_c = pi_c ** ((GAMMA_C - 1) / (GAMMA_C * e_c))
        if pi_c is None:
            pi_c = tau_c ** (GAMMA_C * e_c / (GAMMA_C - 1))

    if eta_c is not None:
        if tau_c is None:
            tau_c = (((pi_c ** ((GAMMA_C - 1) / (GAMMA_C))) - 1) / eta_c) + 1
        if pi_c is None:
            pi_c = ((tau_c - 1) * eta_c + 1)**(GAMMA_C / (GAMMA_C - 1))

    Tt3 = Tt2 * tau_c
    Pt3 = Pt2 * pi_c

    Compressor.eta = eta_c
    Compressor.pi = pi_c
    Compressor.tau = tau_c
    Compressor.e = e_c

    return Tt3, Pt3

def burner (Tt3, Pt3, QR, pi_b, f=None, Tt4=None, tau_b=None, eta_b=None, tau_lambda=None):
    """Calculate burner outlet conditions given inlet total temperature and pressure, heat release, and fuel-to-air ratio."""
    
    if tau_lambda is not None:
        Tt4 = T0 * tau_lambda

    if Tt4 is None and f is not None and eta_b is not None:
        Tt4 = (((CP_C/CP_H)*Tt3)+(f*QR*eta_b))/(1+f)

    if f is None and Tt4 is not None and eta_b is not None:
        f = ((CP_H * Tt4) - (CP_C * Tt3)) / (QR * eta_b - CP_H * Tt4)

    if tau_b is None:
        tau_b = Tt4 / Tt3

    Pt4 = Pt3 * pi_b

    Burner.pi = pi_b
    Burner.eta = eta_b
    Burner.tau = tau_b

    return Tt4, Pt4

def turbine (Tt4, Pt4, eta_t=None, pi_t=None, tau_t=None, e_t=None):
    """Calculate turbine outlet conditions given inlet total temperature and pressure, pressure ratio, and efficiency."""

    if eta_t is None and e_t is not None:
        if tau_t is None:
            tau_t = pi_t ** ((GAMMA_H - 1) / (GAMMA_H * e_t))
        if pi_t is None:
            pi_t = tau_t ** (GAMMA_H * e_t / (GAMMA_H - 1))

    if eta_t is not None:
        if tau_t is None:
            tau_t = 1 - eta_t * (1 - ((pi_t ** ((GAMMA_H - 1) / GAMMA_H))))
        if pi_t is None:
            pi_t = ((1 - ((1 - tau_t) / eta_t))) ** (GAMMA_H / (GAMMA_H - 1))

    Tt5 = Tt4 * tau_t
    Pt5 = Pt4 * pi_t

    Turbine.eta = eta_t
    Turbine.pi = pi_t
    Turbine.tau = tau_t
    Turbine.e = e_t

    return Tt5, Pt5

def nozzle (Tt7, Pt7, eta_n=None, pi_n=None, NPR=None, p_ratio=1):
    """Calculate nozzle outlet conditions given turbine outlet total temperature and pressure, and freestream Mach number."""

    if pi_n is None and eta_n is not None:
        term = (NPR * (p_ratio)) ** ((GAMMA_H - 1) / GAMMA_H)
        pi_n = (term - (eta_n * (term - 1))) ** (-(GAMMA_H / (GAMMA_H - 1))) 

    Nozzle.eta = eta_n
    Nozzle.pi = pi_n

    Tt9 = Tt7  #Adiabatic nozzle
    Pt9 = Pt7 * pi_n

    return Tt9, Pt9

def afterburner (Tt5, Pt5, QR_AB, pi_ab=None, f_ab=None, Tt7=None, eta_ab=None, tau_lambda_ab=None):
    """Calculate afterburner outlet conditions given turbine outlet total temperature and pressure, heat release, and fuel-to-air ratio."""
    
    if tau_lambda_ab is not None and Tt7 is None:
        Tt7 = T0 * tau_lambda_ab

    if Tt7 is None and f_ab is not None and eta_ab is not None:
        Tt7 = (((CP_H*Tt5)+(f_ab*QR_AB*eta_ab))/(1+f_ab))

    if f_ab is None and Tt7 is not None and eta_ab is not None:
        f_ab = ((CP_H * Tt7) - (CP_H * Tt5)) / (QR_AB * eta_ab - CP_H * Tt7)

    if tau_ab is None:
        tau_ab = Tt7 / Tt5

    Pt7 = Pt5 * pi_ab

    return Tt7, Pt7