from dataclasses import dataclass
import data_parse

@dataclass
class Station:
    name: str
    eta: float = None  # Isentropic efficiency
    pi: float = None   # Pressure ratio
    tau: float = None  # Temperature ratio
    e: float = None    # Adiabatic efficiency


input_data = data_parse.read_input_json('input_parameters.json')

# ---- Constants ----
Constants = input_data['Constants']

GAMMA_C  = Constants['GAMMA_C']    # Ratio of specific heats for air
GAMMA_T  = Constants["GAMMA_T"]    # Ratio of specific heats for combustion gases
GAMMA_AB = Constants["GAMMA_AB"]   # Ratio of specific heats for afterburner gases
R        = 287                     # Specific gas constant for air in J/(kg·K)
CP_C     = Constants["CP_C"]       # Specific heat at constant pressure for air in J/(kg·K)
CP_T     = Constants["CP_T"]       # Specific heat at constant pressure for combustion gases in J/(kg·K)
CP_AB    = Constants["CP_AB"]      # Specific heat at constant pressure for afterburner gases in J/(kg·K)
QR       = Constants["QR"]         # Heat release from fuel in J/kg
QR_AB    = Constants["QR_AB"]      # Heat release from afterburner fuel in J/kg


Freestream = Station("Freestream")
Inlet = Station("Inlet")
Compressor = Station("Compressor")
Burner = Station("Burner")
Turbine = Station("Turbine")
Nozzle = Station("Nozzle")
Mixer = Station("Mixer")
Afterburner = Station("Afterburner")
Turbofan = Station("Turbofan")


# ---- Input Conditions ----
M0 = 2.0       # Freestream Mach number
T0 = 228        # Freestream temperature in K
P0 = 10000      # Freestream pressure in Pa


tau_lambda_ab = 11  # Afterburner fuel-to-air temperature ratio

Inlet.pi = 0.88

Compressor.pi = 12
Compressor.e = 0.90

Burner.eta = 0.98
Burner.pi = 0.95
tau_lambda = 8        # Burner outlet and freestream temperature ratio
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