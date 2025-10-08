import itertools

def solve_cryptarithmetic():
    letters = "SENDMORY"   # unique letters in the puzzle
    digits = range(10)     # possible digits 0–9

    for perm in itertools.permutations(digits, len(letters)):
        s, e, n, d, m, o, r, y = perm

        # Leading letters can't be zero
        if s == 0 or m == 0:
            continue

        send = 1000*s + 100*e + 10*n + d
        more = 1000*m + 100*o + 10*r + e
        money = 10000*m + 1000*o + 100*n + 10*e + y

        if send + more == money:
            print(f"SEND = {send}, MORE = {more}, MONEY = {money}")
            return

solve_cryptarithmetic()
