from itertools import permutations

def solve_crypt_arithmetic():
    letters = "SENDMORY"
    for digits in permutations(range(10), len(letters)):
        values = dict(zip(letters, digits))
        if values["S"] == 0 or values["M"] == 0:
            continue

        send = 1000*values["S"] + 100*values["E"] + 10*values["N"] + values["D"]
        more = 1000*values["M"] + 100*values["O"] + 10*values["R"] + values["E"]
        money = (10000*values["M"] + 1000*values["O"] +
                 100*values["N"] + 10*values["E"] + values["Y"])

        if send + more == money:
            return values, send, more, money
    return None

if __name__ == "__main__":
    answer = solve_crypt_arithmetic()
    print("CRYPT-ARITHMETIC: SEND + MORE = MONEY")
    if answer:
        values, send, more, money = answer
        print("Digit assignment:")
        for letter in sorted(values):
            print(f"{letter} = {values[letter]}")
        print("\nVerified equation:")
        print(f"{send} + {more} = {money}")
    else:
        print("No solution found.")
