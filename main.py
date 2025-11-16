
print("Engine Calculation:\n")
print("1. Turbojet with Afterburner\n")
print("2. Afterburning Turbofan with Mixed Exhaust")

import solution
from input import var


if var == 1:
    solution.output("Turbojet_AB")
if var == 2:
    solution.output("Turbofan_Mixed")

print("Calculation complete. Output written to json file.")