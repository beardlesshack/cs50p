# prompts the user for a date, anno Domini, in month-day-year order,
# formatted like 9/8/1636 or September 8, 1636, wherein the month in the latter might be any of the values in the list below:
# Then output that same date in YYYY-MM-DD format. If the user’s input is not a valid date in either format,
# prompt the user again. Assume that every month has no more than 31 days; no need to validate whether a month has 28, 29, 30, or 31 days.
def main():

    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    while True:
        date = input("Date: ").strip()

        # Case 1: Format M/D/YYYY (e.g., 9/8/1636)
        if "/" in date:
            try:
                m, d, y = date.split("/")
                month = int(m)
                day = int(d)
                year = int(y)

                # Validate ranges
                if 1 <= month <= 12 and 1 <= day <= 31:
                    break
            except ValueError:
                pass

        # Case 2: Format Month Day, Year (e.g., September 8, 1636)
        elif "," in date:
            try:
                # Split by space to separate Month, Day, and Year
                # Expected: ["September", "8,", "1636"]
                parts = date.split(" ")

                # Verify we have exactly 3 parts
                if len(parts) == 3:
                    month_str = parts[0]
                    day_str = parts[1].replace(",", "") # Remove comma from "8,"
                    year_str = parts[2]

                    if month_str in months:
                        month = months.index(month_str) + 1
                        day = int(day_str)
                        year = int(year_str)

                        if 1 <= day <= 31:
                            break
            except (ValueError, IndexError):
                pass

    # Print with leading zeros (YYYY-MM-DD)
    print(f"{year:04}-{month:02}-{day:02}")

if __name__ == "__main__":
    main()

