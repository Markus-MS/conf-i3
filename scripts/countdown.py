#!/usr/bin/env python3
import datetime

# --- CONFIGURATION ---
# Set the name of your event
EVENT_NAME = "Thesis"
# Set your target date in YYYY-MM-DD format
TARGET_DATE = "2025-10-15"
# --- END CONFIGURATION ---

def main():
    """
    Calculates and prints the number of days until a target date.
    """
    try:
        today = datetime.date.today()
        target = datetime.datetime.strptime(TARGET_DATE, "%Y-%m-%d").date()
        
        delta = target - today
        days_left = delta.days

        if days_left > 0:
            # Full text: "Vacation: 90 days"
            # You can customize the icon or text here
            print(f" {EVENT_NAME}: {days_left} days")
        elif days_left == 0:
            print(f" {EVENT_NAME} is Today!")
        else:
            # If the date has passed, don't show anything.
            # You could also show a message like "Event has passed".
            print("")

    except ValueError:
        print("Error: Invalid date format in script.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
