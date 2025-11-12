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
Other_constants = input_data['Other_inputs']

GAMMA_C  = Constants['GAMMA_C']    # Ratio of specific heats for air
GAMMA_T  = Constants["GAMMA_T"]    # Ratio of specific heats for combustion gases
GAMMA_AB = Constants["GAMMA_AB"]   # Ratio of specific heats for afterburner gases
R        = 287                     # Specific gas constant for air in J/(kg·K)
CP_C     = Constants["CP_C"]       # Specific heat at constant pressure for air in J/(kg·K)
CP_T     = Constants["CP_T"]       # Specific heat at constant pressure for combustion gases in J/(kg·K)
CP_AB    = Constants["CP_AB"]      # Specific heat at constant pressure for afterburner gases in J/(kg·K)
QR       = Constants["QR"]         # Heat release from fuel in J/kg
QR_AB    = Constants["QR_AB"]      # Heat release from afterburner fuel in J/kg

"""Needs to be extracted from json file data"""
Freestream = Station("Freestream")
Inlet = Station("Inlet")
Compressor = Station("Compressor")
Burner = Station("Burner")
Turbine = Station("Turbine")
Nozzle = Station("Nozzle")
Mixer = Station("Mixer")
Afterburner = Station("Afterburner")
Turbofan = Station("Turbofan")

station_tuple = (Freestream, Inlet, Compressor, Burner, Turbine, Nozzle, Mixer, Afterburner, Turbofan)


for s in station_tuple:
    s.eta, s.pi, s.tau, s.e = input_data['Stations'][s.name].values()


# ---- Input Conditions ----
M0 = Other_constants["M0"]        # Freestream Mach number
T0 = Other_constants["T0"]        # Freestream temperature in K
P0 = Other_constants["P0"]        # Freestream pressure in Pa

tau_lambda = Other_constants["tau_lambda"]   # Burner outlet and freestream temperature ratio
f_input = Other_constants["f"]        # Fuel-to-air ratio
Burner_outlet_temp = Other_constants["Burner_outlet_temp"]  # Burner outlet temperature in K

eta_m = Other_constants["Turbine_mechanical_efficiency"]      # Mechanical efficiency of turbine

tau_lambda_ab = Other_constants["tau_lambda_ab"]  # Afterburner fuel-to-air temperature ratio
f_ab_input = Other_constants["f_ab"]      # Afterburner fuel-to-air ratio
Afterburner_outlet_temp = Other_constants["Afterburner_outlet_temp"]  # Afterburner outlet temperature in K

p_ratio = Other_constants["p_ratio"]  # P9 / P0
NPR = Other_constants["NPR"]          # Nozzle pressure ratio