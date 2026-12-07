i = [x[:-1] for x in open("in/06.txt").readlines()]
g = {}
for x in i:
    a,b = x.split('-')
    for c in b.split(','):
        for d,e in [[a,c],[c,a]]:
            gd = g.get(d,set())
            gd.add(e)
            g[d] = gd

frontier = set([n for n in g.keys() if len(g[n])==2])
searched = set()
while(len(frontier)!=1):
    searched.update(frontier)
    frontier = set([nn for n in frontier for nn in g[n] if nn not in searched])
print(frontier.pop())


# I am lazy today :(

import math

size = int(math.sqrt(len(g.keys())))
m = [[None for _ in range(size)] for _ in range(size)]
corners = [n for n in g.keys() if len(g[n])==2]
edges = [n for n in g.keys() if len(g[n])==3]
inners = [n for n in g.keys() if len(g[n])==4]

m[0][0] = corners.pop()
for i in range(1,size-1):
    m[0][i] = [n for n in edges if m[0][i-1] in g[n]][0]
    edges.remove(m[0][i])
m[0][size-1] = [n for n in corners if m[0][size-2] in g[n]][0]
corners.remove(m[0][size-1])

for i in range(1,size-1):
    m[i][size-1] = [n for n in edges if m[i-1][size-1] in g[n]][0]
    edges.remove(m[i][size-1])
m[size-1][size-1] = [n for n in corners if m[size-2][size-1] in g[n]][0]
corners.remove(m[size-1][size-1])

for i in range(size-2,0,-1):
    m[size-1][i] = [n for n in edges if m[size-1][i+1] in g[n]][0]
    edges.remove(m[size-1][i])
m[size-1][0] = [n for n in corners if m[size-1][1] in g[n]][0]
corners.remove(m[size-1][0])

for i in range(size-2,0,-1):
    m[i][0] = [n for n in edges if m[i+1][0] in g[n]][0]
    edges.remove(m[i][0])

for x in range(1,size-1):
    for y in range(1,size-1):
        m[x][y] = [n for n in inners if n in g[m[x][y-1]] and n in g[m[x-1][y]]][0]
        inners.remove(m[x][y])
        if(m[x][y] in ['1','2','3','2026']):
            print(f"{m[x][y]}: {x},{y}")

# and solve by hand now :(
