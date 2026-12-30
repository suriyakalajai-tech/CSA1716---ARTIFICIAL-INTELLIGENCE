"""Experiment 6: Vacuum Cleaner Problem
A simple two-room intelligent agent that cleans dirty rooms.
"""

def vacuum_cleaner():
    rooms = {
        "A": "Dirty",
        "B": "Dirty"
    }
    location = "A"
    actions = []

    print("Initial environment:", rooms)
    print("Initial vacuum location:", location)

    while "Dirty" in rooms.values():
        if rooms[location] == "Dirty":
            rooms[location] = "Clean"
            actions.append(f"Suck dirt in room {location}")
        else:
            location = "B" if location == "A" else "A"
            actions.append(f"Move to room {location}")

    actions.append("NoOp (all rooms are clean)")

    print("\nActions performed:")
    for step, action in enumerate(actions, start=1):
        print(f"{step}. {action}")

    print("\nFinal environment:", rooms)
    print("Result: Both rooms are clean.")


if __name__ == "__main__":
    vacuum_cleaner()
