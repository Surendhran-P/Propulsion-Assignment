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

def output_object (stations):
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

def write_output_json (filepath, data):
    """Write output data to a JSON file."""
    with open(filepath, 'w') as file:
        json.dump(data, file, indent=4)