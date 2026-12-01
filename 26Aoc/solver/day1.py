x=[int(id) for id in open('in/01.txt').readlines()]
items = {}
for y in x: items[y] = items.get(y,0)+1
for f in [max,min]:
    mult = 1
    for _ in range(3):
        id = f(items.items(),key=lambda i: i[1])[0]
        mult *= id
        items.pop(id)
    print(mult)