a = [3, 5, 2, 7, 6,2, 7]  
b = [4, 5, 2, 5, 3, 3, 4, 4]
both = []
only_a = []
only_b = []

for each in a:
    for ech in b:
        if each == ech and each not in both:
            both.append(each)
print(f"item in both: {both}")

for each in a:
    if each not in b and each not in only_a:
            only_a.append(each)
print(f"items in only_a: {only_a}")

for ea in b:
    if ea not in a and ea not in only_b:
         only_b.append(ea)
print(f"items in only_b: {only_b}")

'''
for ea in a:
    for eac in c:
        if ea != eac:
            d.add(ea)
        else:
            continue
print(d)
'''
"""
Loop through b and loop through a . 
Print out a list of the items that exist in both and also print out the item that only a has and also the one that only b has .
"""
"""
a. Print both a and b
b. Print a alone
c. Print b alone  
"""