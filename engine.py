from input import *

'''
---- Order of inputs and outputs ----
    
   Inputs -> [Mach number, Temperature (K), Pressure (Pa), Isentropic efficiency, Pressure ratio, Temperature ratio, Adiabatic efficiency]
   Outputs -> [Total Temperature at station (K), Total Pressure at station (Pa)]

'''

def freestream (M0, T0, P0):
    """Calculate freestream total temperature and pressure given Mach number, temperature, and pressure."""
    Tt0 = T0 * (1 + (GAMMA_C - 1) / 2 * M0**2)
    Pt0 = P0 * (1 + (GAMMA_C - 1) / 2 * M0**2)**(GAMMA_C / (GAMMA_C - 1))

    tau_r = Tt0 / T0
    pi_r = Pt0 / P0

    a0 = (GAMMA_C * R * T0) ** 0.5
    V0 = M0 * a0

    Freestream.tau = tau_r
    Freestream.pi = pi_r

    return Tt0, Pt0, V0, a0

def inlet (M0, Tt0, Pt0, eta_d=1, pi_d=None):
    """Calculate inlet conditions given freestream Mach number, temperature, and pressure."""

    # Inlet parameters
    if pi_d is None:
        pi_d = ((1 + eta_d * ((GAMMA_C-1)/2) * (M0**2))**(GAMMA_C / (GAMMA_C - 1)))/Inlet.pi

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
        Tt4 = (CP_C *T0 * tau_lambda)/ CP_T

    if Tt4 is None and f is not None and eta_b is not None:
        Tt4 = (((CP_C/CP_T)*Tt3)+(f*QR*eta_b))/(1+f)

    if Tt4 is not None and f is None and eta_b is not None:
        new_f = ((CP_T * Tt4) - (CP_C * Tt3)) / (QR * eta_b - CP_T * Tt4)

    if f is not None:
        new_f = f
    
    if tau_b is None:
        tau_b = Tt4 / Tt3

    Pt4 = Pt3 * pi_b

    Burner.pi = pi_b
    Burner.eta = eta_b
    Burner.tau = tau_b

    return Tt4, Pt4, new_f

def turbine (Tt4, Pt4, Tt3, Tt2, f, eta_t=None, pi_t=None, tau_t=None, e_t=None, eta_m=1, alpha=0):
    """Calculate turbine outlet conditions given inlet total temperature and pressure, pressure ratio, and efficiency."""

    while tau_t is None or pi_t is None:
        if eta_t is None and e_t is not None:
            if tau_t is None and pi_t is not None:
                tau_t = pi_t ** (((GAMMA_T - 1) * e_t) / GAMMA_T )
            if pi_t is None and tau_t is not None:
                pi_t = tau_t ** (GAMMA_T / ((GAMMA_T - 1) * e_t))

        if eta_t is not None:
            if tau_t is None:
                tau_t = 1 - eta_t * (1 - ((pi_t ** ((GAMMA_T - 1) / GAMMA_T))))
            if pi_t is None:
                pi_t = ((1 - ((1 - tau_t) / eta_t))) ** (GAMMA_T / (GAMMA_T - 1))

        if tau_t is None and eta_m is not None:
            tau_t = 1 - ((CP_C * (Tt3 - Tt2))/((1 + f) * CP_T * Tt4 * eta_m))

    if Fan.pi is not None:
        alpha_new = (eta_m * (1 + f) * (1 - Turbine.tau) * tau_lambda) / (Freestream.tau * (Fan.tau - 1))

    Tt5 = Tt4 * tau_t
    Pt5 = Pt4 * pi_t

    Turbine.eta = eta_t
    Turbine.pi = pi_t
    Turbine.tau = tau_t
    Turbine.e = e_t

    return Tt5, Pt5, alpha_new

def nozzle (Tt7, Pt7, eta_n=None, pi_n=None, NPR=None, p_ratio=1, pi_fd=None):
    """Calculate nozzle outlet conditions given turbine outlet total temperature and pressure, and freestream Mach number."""

    if pi_n is None and eta_n is not None:
        term = (NPR * (p_ratio)) ** ((GAMMA_T - 1) / GAMMA_T)
        pi_n = (term - (eta_n * (term - 1))) ** (-(GAMMA_T / (GAMMA_T - 1))) 

    if pi_fd is not None or Fan.pi is not None:
        if pi_fd is None:
            pi_fd = 1
        pi_n = (pi_fd * Fan.pi) / (Burner.pi * Compressor.pi)


    Tt9 = Tt7  #Adiabatic nozzle
    Pt9 = Pt7 * pi_n

    Nozzle.eta = eta_n
    Nozzle.pi = pi_n

    return Tt9, Pt9

def afterburner (Tt6, Pt6, QR_AB, pi_ab=None, f_ab=None, f=None, eta_ab=None, tau_lambda_ab=None, tau_ab=None, Tt7=None):
    """Calculate afterburner outlet conditions given turbine outlet total temperature and pressure, heat release, and fuel-to-air ratio."""
    
    if tau_lambda_ab is not None and Tt7 is None:
        Tt7 = (T0 * CP_C * tau_lambda_ab) / (CP_AB)

    if Tt7 is None and f_ab is not None and eta_ab is not None:
        Tt7 = ((((CP_T * Tt6) * (1+f)) + (f_ab * QR_AB * eta_ab))/(1 + f_ab + f))

    if f_ab is None and Tt7 is not None and eta_ab is not None:
        new_f_ab = ((1 + f) * ((CP_AB * Tt7) - (CP_T * Tt6))) / (QR_AB * eta_ab - CP_AB * Tt7)

    if tau_ab is None:
        tau_ab = Tt7 / Tt6

    Pt7 = Pt6 * pi_ab

    Afterburner.pi_ab = pi_ab
    Afterburner.eta_ab = eta_ab
    Afterburner.tau_ab = tau_ab

    return Tt7, Pt7, new_f_ab

def fan (Tt2, Pt2, eta_f=None, pi_f=None, tau_f=None, e_f=None):
   
    if e_f is not None:
        if tau_f is None:
            tau_f = pi_f ** ((GAMMA_C - 1) / (GAMMA_C * e_f))
        if pi_f is None:
            pi_f = tau_f ** (GAMMA_C * e_f / (GAMMA_C - 1))

    if eta_f is not None:
        if tau_f is None:
            tau_f = (((pi_f ** ((GAMMA_C - 1) / (GAMMA_C))) - 1) / eta_f) + 1
        if pi_f is None:
            pi_f = ((tau_f - 1) * eta_f + 1)**(GAMMA_C / (GAMMA_C - 1))


    Pt12 = Pt2 * pi_f
    Tt12 = Tt2 * tau_f
   
    Fan.eta = eta_f
    Fan.pi = pi_f
    Fan.tau = tau_f
    Fan.e = e_f

    return Tt12, Pt12

def duct (Tt13, Pt13, pi_fd=1):

    if pi_fd is None:
        pi_fd = 1

    Pt15 = Pt13 * pi_fd
    Tt15 = Tt13

    return Tt15, Pt15

def mixer (f, alpha, tau_lambda):
    
    CP_M = (CP_T + (alpha * CP_C)) / (1 + alpha)

    Tt7 = (CP_C * T0) * (((1 + f) * Turbine.tau * tau_lambda) + (alpha * Fan.tau * Freestream.tau)) / ((1 + f + alpha) * CP_M)
    

    return Tt7, Pt7



def engine_outlet_static (Tt9, Pt9, p_ratio):
    """Calculate engine outlet static temperature and pressure."""

    P9 = P0 * p_ratio
    M9 = ((2 / (GAMMA_AB - 1)) * ((Pt9/P9)**((GAMMA_AB - 1)/GAMMA_AB) - 1))**0.5
    
    T9 = Tt9 / (1 + ((GAMMA_AB - 1) / 2) * M9**2)

    V9 = M9 * ((GAMMA_AB * R * T9) ** 0.5)

    return T9, P9, M9, V9

def specific_thrust (V9, V0, f, f_ab, p_ratio, T9):
    """Calculate specific thrust of the engine."""

    ST = (1 + f + f_ab) * V9 * (1 + (((1 - (p_ratio)) * T9 * R) / (V9 ** 2))) - V0
    return ST

def tsfc (ST, f, f_ab):
    """Calculate thrust specific fuel consumption of the engine."""

    TSFC = (f + f_ab) / ST
    return TSFC


def thermal_efficiency (V0, V9, f, f_ab):
    """Calculate thermal efficiency of the engine."""

    eta_th = (((1 + f + f_ab) * (V9 ** 2 / 2)) - ((V0 ** 2)/2)) / ( (f * QR) + (f_ab * QR_AB) )

    return eta_th

def propulsive_efficiency (ST, V0, V9, f, f_ab):
    """Calculate propulsive efficiency of the engine."""

    eta_p = (2 * ST * V0) / (((1+f+f_ab) * V9 ** 2) - (V0 ** 2))
    return eta_p

def overall_efficiency (eta_th, eta_p):
    """Calculate overall efficiency of the engine."""

    eta_o = eta_th * eta_p
    return eta_o

def bypass_ratio ():
    pass