
distance = 0

r_amt = 0
o_amt = 0
y_amt = 0
g_amt = 0
b_amt = 0
v_amt = 0

with open("day2/input.txt") as f:
    for next in f.readline():
        match next:
            case "r": r_amt += 1
            case "o": o_amt += 1
            case "y": y_amt += 1
            case "g": g_amt += 1
            case "b": b_amt += 1
            case "v": v_amt += 1

# Cursed math
distance = r_amt * 6 + 5 + (v_amt - 1) * 6 + 5 + (b_amt - 1) * 6 + 5 + (g_amt - 1) * 6 + 5 + (y_amt - 1) * 6 + 5 + (o_amt - 1) * 6

print(distance)
