from z3 import Int, Solver, Real

known = {} 
offset = {}
between = []

allids = set()

for l in open('in/07.txt').readlines():
    ls = l[:-1].split(' ')
    match len(ls):
        case 4:
            known.update({ls[0]: [int(x) for x in ls[3].split(',')]})
            allids.add(ls[0])
        case 5:
            offset[ls[0]] = offset.get(ls[0],{})
            offset[ls[0]][ls[4]] = [int(x) if x[0]=='-' else int(x[1:]) for x in ls[2].split(',')]
            allids.update([ls[0],ls[4]])
        case _:
            between.append([ls[0],ls[3],ls[5]])
            between.append([ls[0],ls[5],ls[3]])
            allids.update([ls[0],ls[3],ls[5]])

ids = {}
for id in allids:
    ids[id] = (Real(id+"0"),Real(id+"1"))
s = Solver()
for k,[x,y] in known.items():
    s.add(ids[k][0] == x)
    s.add(ids[k][1] == y)

for n in offset.keys():
    for nn in offset[n].keys():
        dx,dy = offset[n][nn]
        s.add(ids[n][0] == ids[nn][0]+dx)
        s.add(ids[n][1] == ids[nn][1]+dy)

for n,a,b in between:
    s.add(ids[n][0] == (ids[a][0] + ids[b][0])/2)
    s.add(ids[n][1] == (ids[a][1] + ids[b][1])/2)

print(s.check())
m = s.model()
print(m[ids['SHOVEL'][0]],m[ids['SHOVEL'][1]])
print(m[ids['X'][0]],m[ids['X'][1]])
