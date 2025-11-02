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

turbojet()
