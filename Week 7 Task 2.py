
import json


def read_task2(file_path):
    """Read data from JSON file."""
    print("Reading...", end="")

    # Open and read the JSON file
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("Done!")
    return data


def save(file_path, data):
    """Save data to JSON file."""
    print("Exporting...", end="")

    # Write data to the JSON file
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print("Done!")


def run_task2():
    """Read and export Futurama data."""
    json_data = read_task2("futurama.json")
    save("exported.json", json_data)


if __name__ == "__main__":
    run_task2()
