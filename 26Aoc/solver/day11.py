inst = open('in/11.txt').readlines()
acc = 2026
for i in inst:
    i = i.split(' ')
    if len(i) > 5:
        if (i[7] == '<' and not acc < int(i[8][:-1])) or (i[7] == '>' and not acc > int(i[8][:-1])):
            continue
    acc = acc + int(i[4]) if i[3] == '+' else int(i[2]) - acc
print(acc)

#part 2

locations = [(2026,1)] #ranges (start,size)
for e,i in enumerate(inst[::-1]):
    i = i.split(' ')
    new_locs = [(r-int(i[4]),s) if i[3] == '+' else (int(i[2])-(r+s-1),s) for (r,s) in locations]
    if len(i) > 5:
        op = i[7]
        limit = int(i[8][:-1])
        old_new_locs = []
        for r,s in locations:
            if op != '<':
                old_new_locs.append((r,min(s,limit-r+1)))
                #print(f"1: {r},{s} -> {old_new_locs[-1]}")
            else:
                old_new_locs.append((max(r,limit),min(s,r+s-limit)))
                #print(f"2: {r},{s} -> {old_new_locs[-1]}")
        for r,s in new_locs:
            if op == '<':
                old_new_locs.append((r,min(s,limit-r)))
                #print(f"3: {r},{s} -> {old_new_locs[-1]}")
            else:
                old_new_locs.append((max(limit+1,r),min(s,r+s-limit-1)))
                #print(f"4: {r},{s} -> {old_new_locs[-1]}")
        new_locs = old_new_locs

    new_locs = sorted(new_locs, key= lambda x: x[0])
    locations = []
    start,size = new_locs[0]
    for r,s in new_locs[1:]:
        if r > start+size:
            if(size > 0):
                locations.append((start,size))
            start,size = r,s
            continue
        size = max(r-start+s,size)
    if size > 0:
        locations.append((start,size))

print(sum([s for _,s in locations]))
