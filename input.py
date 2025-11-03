from dataclasses import dataclass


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
Afterburner = Station()
Turbofan = Station()


# ---- Constants ----
GAMMA_C  = 1.4   # Ratio of specific heats for air
GAMMA_T  = 1.33  # Ratio of specific heats for combustion gases
GAMMA_AB = 1.30  # Ratio of specific heats for afterburner gases
R        = 287   # Specific gas constant for air in J/(kg·K)
CP_C     = 1004  # Specific heat at constant pressure for air in J/(kg·K)
CP_T     = 1156  # Specific heat at constant pressure for combustion gases in J/(kg·K)
CP_AB = 1243  # Specific heat at constant pressure for afterburner gases in J/(kg·K)


# ---- Input Conditions ----
M0 = 2.0       # Freestream Mach number
T0 = 228        # Freestream temperature in K
P0 = 10000      # Freestream pressure in Pa
QR = 42e6       # Heat release from fuel in J/kg

QR_AB = 42e6    # Heat release from afterburner fuel in J/kg
tau_lambda_ab = 11  # Afterburner fuel-to-air temperature ratio


Inlet.pi = 0.88

Compressor.pi = 12
Compressor.e = 0.90

Burner.eta = 0.98
Burner.pi = 0.95
tau_lambda = 8  # Burner outlet and freestream temperature ratio
f_input = None        # Fuel-to-air ratio
Burner_outlet_temp = None

Turbine.e = 0.82
eta_m = 0.995

Afterburner.tau = 11
Afterburner.eta = 0.98
Afterburner.pi = 0.93
f_ab = None
Afterburner_outlet_temp = None

Nozzle.pi = 0.93
p_ratio = 1
NPR = None