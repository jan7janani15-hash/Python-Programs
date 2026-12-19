import json
def read_file():
    with open("sales.json","r") as f:
        data=json.load(f)
        return sum(data)
try:
    total=read_file()
except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError:
    print("Invalid JSON")
else:
    print("Total:",total)
finally:
    print("Done")