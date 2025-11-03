from engine import *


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
    Tt7, Pt7 = afterburner(Tt5, Pt5, QR_AB, Afterburner.pi, f_ab, f, Afterburner.eta, tau_lambda_ab, Afterburner.tau, Afterburner_outlet_temp)
    Tt9, Pt9 = nozzle(Tt7, Pt7, Nozzle.eta, Nozzle.pi, NPR, p_ratio)

    print("Inlet", Inlet)
    print("Compressor", Compressor)
    print("Burner", Burner)
    print("Turbine", Turbine)
    print("Afterburner", Afterburner)
    print("Nozzle", Nozzle)

turbojet_ab()