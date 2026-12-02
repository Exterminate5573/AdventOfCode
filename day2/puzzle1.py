
pattern = "roygbv"
distance = 0

with open("day2/input.txt") as f:
    for next in f.readline():
        while True:
            distance += 1
            current = pattern[distance % 6]

            if current is next:
                break


print(distance)