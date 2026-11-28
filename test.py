import time

carbrands = ["Audi", "Bmw", "Mercedes"]
planebrands = ["Boeing", "Airbus", "Cessna"]

class vehicle:
    def __init__(self, brand, fuel_volume):
        self.brand = brand
        self.fuel_volume = fuel_volume

def carbrands_string():
    return "\n".join(carbrands)

def planebrands_string():
    return "\n".join(planebrands)

def user_choice():
    user_input_vehicle = input("Choose what type of vehicle you want; car, plane: ")
    if user_input_vehicle.lower() == "car":
        user_input_carbrands = input(f"\nChoose what brand you want: \n{carbrands_string()}\n--->")
        if user_input_carbrands in carbrands:
            car = vehicle(user_input_carbrands, 50)
            print("Choosing your car...")

            time.sleep(1.5)

            print(car.brand)

    elif user_input_vehicle.lower() == "plane":
        user_input_planebrands = input(f"Choose what brand you want: \n{planebrands_string()}\n")
        if user_input_planebrands in planebrands:
            plane = vehicle(user_input_planebrands, 10000)
            print("Choosing your plane...")

            time.sleep(1.5)

            print(plane.brand)