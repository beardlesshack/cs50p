def main():
    # 1. Initialize a dictionary with one key-value pair
    spacecraft = {"name": "James Webb Space Telescope"}

    # 2. Use .update() to add multiple new keys at once
    # This is more efficient than adding them one by one
    spacecraft.update({"distance": 0.01, "orbit": "Sun"})

    # 3. Call the reporting function and print the returned string
    print(create_report(spacecraft))

def create_report(spacecraft):
    # 4. Use an f-string with triple quotes (""")
    # This preserves the visual layout (the "REPORT" header) exactly as typed
    # 5. Use .get() instead of brackets []
    # This prevents a crash if a key (like "orbit") is missing by returning "Unknown"
    return f"""
    ========== REPORT ==========

    Name: {spacecraft.get("name", "Unknown")}
    Distance: {spacecraft.get("distance", "Unknown")} AU
    Orbit: {spacecraft.get("orbit", "Unknown")}

    ===========================
    """

# 6. Standard boilerplate for CS50 scripts
# Ensures main() only runs if you run this file directly (not if you import it)
if __name__ == "__main__":
    main()
