import json


def read_input_json (filepath):
    """Read input parameters from a JSON file."""
    
    try:
        with open(filepath, 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Error: The file {filepath} was not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: The file {filepath} is not a valid JSON.")
        return None
    
    return data

def output_station (stations):
    """Create a dictionary representation of the station data."""

    output = {}
    for station in stations:
        output[station.name] = {
            'eta': station.eta,
            'pi': station.pi,
            'tau': station.tau,
            'e': station.e
        }

    return output

def output_temperature (temps):
    """Create a dictionary representation of the temperature data."""

    temp_names = ['Tt0', 'Tt2', 'Tt3', 'Tt4', 'Tt5','Tt6', 'Tt7', 'Tt9', 'Tt13', 'Tt15']
    output = {}
    for name, value in zip(temp_names, temps):
        output[name] = value

    return output

def output_pressure (pressures):
    """Create a dictionary representation of the pressure data."""

    pressure_names = ['Pt0', 'Pt2', 'Pt3', 'Pt4', 'Pt5', 'Pt6', 'Pt7', 'Pt9', 'Pt13', 'Pt15']
    output = {}
    for name, value in zip(pressure_names, pressures):
        output[name] = value

    return output

def write_output_json (filepath, data):
    """Write output data to a JSON file."""
    
    with open(filepath, 'w') as file:
        json.dump(data, file, indent=4)