from engine import *

@dataclass
class Temperature:
    Tt0: float = None
    Tt2: float = None
    Tt3: float = None
    Tt4: float = None
    Tt5: float = None
    Tt7: float = None
    Tt9: float = None

def turbojet():
    Tt0, Pt0 = freestream(M0, T0, P0)
    Tt2, Pt2 = inlet(M0, Tt0, Pt0, Inlet.eta, Inlet.pi)
    Tt3, Pt3 = compressor(Tt2, Pt2, Compressor.eta, Compressor.pi, Compressor.tau, Compressor.e)
    Tt4, Pt4, f = burner(Tt3, Pt3, QR, Burner.pi, f_input, Burner_outlet_temp, Burner.tau, Burner.eta, tau_lambda)
    Tt5, Pt5 = turbine(Tt4, Pt4, Tt3, Tt2, f, Turbine.eta, Turbine.pi, Turbine.tau, Turbine.e, eta_m)
    Tt9, Pt9 = nozzle(Tt5, Pt5, Nozzle.eta, Nozzle.pi, NPR, p_ratio)

    print("Inlet", Inlet)
    print("Compressor", Compressor)
    print("Burner", Burner)
    print("Turbine", Turbine)
    print("Nozzle", Nozzle)


def turbojet_ab():
    Tt0, Pt0 = freestream(M0, T0, P0)
    Tt2, Pt2 = inlet(M0, Tt0, Pt0, Inlet.eta, Inlet.pi)
    Tt3, Pt3 = compressor(Tt2, Pt2, Compressor.eta, Compressor.pi, Compressor.tau, Compressor.e)
    Tt4, Pt4, f = burner(Tt3, Pt3, QR, Burner.pi, f_input, Burner_outlet_temp, Burner.tau, Burner.eta, tau_lambda)
    Tt5, Pt5 = turbine(Tt4, Pt4, Tt3, Tt2, f, Turbine.eta, Turbine.pi, Turbine.tau, Turbine.e, eta_m)
    Tt7, Pt7, f_ab = afterburner(Tt5, Pt5, QR_AB, Afterburner.pi, f_ab_input, f, Afterburner.eta, tau_lambda_ab, Afterburner.tau, Afterburner_outlet_temp)
    Tt9, Pt9 = nozzle(Tt7, Pt7, Nozzle.eta, Nozzle.pi, NPR, p_ratio)

    Temps = (Tt0, Tt2, Tt3, Tt4, Tt5, Tt7, Tt9)
    Pressures = (Pt0, Pt2, Pt3, Pt4, Pt5, Pt7, Pt9)

    return {
        'stations': data_parse.output_station([Inlet, Compressor, Burner, Turbine, Afterburner, Nozzle]),
        'temperatures': data_parse.output_temperature(Temps),
        'pressures': data_parse.output_pressure(Pressures),
        'other_parameters': {
            'f': f,
            'f_ab': f_ab
        }
    }


data_parse.write_output_json('output_parameters.json', turbojet_ab())