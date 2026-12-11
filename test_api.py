# Call and test the two endpoints
import json
from urllib.request import Request, urlopen

car = {
    "Make": "Toyota", "Type": "Camry", "Year": 2019, "Origin": "Saudi",
    "Color": "White", "Options": "Full", "Engine_Size": 2.5,
    "Fuel_Type": "Gas", "Gear_Type": "Automatic",
    "Mileage": 80000, "Region": "Riyadh"
}

for endpoint in ["predict_price", "predict_gear"]:
    req = Request(f"http://localhost:5000/{endpoint}",
                  data=json.dumps(car).encode(),
                  headers={"Content-Type": "application/json"})
    with urlopen(req) as response:
        print(endpoint, "->", response.read().decode())
