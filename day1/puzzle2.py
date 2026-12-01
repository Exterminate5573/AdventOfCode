from operator import itemgetter

idranks = {}

with open("day1/input.txt") as f:
    for line in f:
        amount = idranks.get(int(line))
        idranks.update({int(line): (amount + 1) if amount is not None else 1})

#Why are python dicts so weird
sorted_by_val = dict(sorted(idranks.items(), key=itemgetter(1), reverse=True))            

k1, v1 = sorted_by_val.popitem()
k2, v2 = sorted_by_val.popitem()
k3, v3 = sorted_by_val.popitem()

print(k1)
print(k2)
print(k3)

calc = k1*k2*k3

print("Output: " + str(calc))