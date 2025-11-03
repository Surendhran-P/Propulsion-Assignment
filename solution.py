from engine import *


def turbojet():
    Tt0, Pt0 = freestream(M0, T0, P0)
    Tt2, Pt2 = inlet(M0, Tt0, Pt0, Inlet.eta, Inlet.pi)
    Tt3, Pt3 = compressor(Tt2, Pt2, Compressor.eta, Compressor.pi, Compressor.tau, Compressor.e)
    Tt4, Pt4 = burner(Tt3, Pt3, QR, Burner.pi, f, Turbine.Tt, Burner.tau, Burner.eta, tau_lambda)

    print("Inlet", Inlet)
    print("Compressor", Compressor)
    print("Burner", Burner)
    print("Turbine", Turbine)


def turbojet_ab():
    Tt0, Pt0 = freestream(M0, T0, P0)
    Tt2, Pt2 = inlet(M0, Tt0, Pt0, Inlet.eta, Inlet.pi)
    Tt3, Pt3 = compressor(Tt2, Pt2, Compressor.eta, Compressor.pi, Compressor.tau, Compressor.e)
    Tt4, Pt4, f_calc = burner(Tt3, Pt3, QR, Burner.pi, f, Burner_outlet_temp, Burner.tau, Burner.eta, tau_lambda)
    Tt5, Pt5 = turbine(Tt4, Pt4, Tt3, Tt2, Turbine.eta, Turbine.pi, Turbine.tau, f)
    Tt7, Pt7 = afterburner(Tt5, Pt5, QR_AB, Afterburner.pi, f_ab, Afterburner.eta, tau_lambda_ab)
    Tt9, Pt9 = nozzle(Tt7, Pt7, Nozzle.eta, Nozzle.pi, NPR, p_ratio)

    print("Inlet", Inlet)
    print("Compressor", Compressor)
    print("Burner", Burner)
    print("Turbine", Turbine)
    print("Afterburner", Afterburner)

turbojet_ab()