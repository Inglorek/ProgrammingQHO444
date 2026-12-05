import json


def read(file_path):
    with open(file_path, "r") as file:
        data = json.load(file)

        print(f"Place Name: {data['location']}")
        print(f"Population Size: {data['population']}")

        for bot in data["bots"]:
            print(f"{bot['name']} has the following stats: {bot['stats']}")


def run():
    read("futurama.json")


if __name__ == "__main__":
    run()