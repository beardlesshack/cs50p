def main():
    for distance in distances.values():
        print(f"{distance} AU is {convert(distance)} m")


distances = {
    "Voyager 1": 163,
    "Voyager 2": 136,
    "Pioneer 10": 80,
    "New Horizons": 58,
    "Pioneer 11": 44,
}

def main():
    # Use .items() to get both the name (key) and distance (value)
    for name, distance in distances.items():
        # Include the 'name' variable in your f-string
        print(f"{name} is {distance} AU from the Sun, which is {convert(distance):.2e} m")

def convert(au):
    # 1 AU is approximately 149,597,870,700 meters
    # 1 AU is approx 1.496e11 meters
    return au * 1.496e11

if __name__ == "__main__":
    main()
