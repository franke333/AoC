inp = [x[:-1] for x in open("in/09.txt").readlines()]
w,h = len(inp[0]),len(inp)
dirs = [(0,-1),(1,0),(0,1),(-1,0)] # U, R, D, L
m = [[[None for _ in dirs] for _ in range(h+2)] for _ in range(w+2)]
T = {
    '|': [True, False, True, False],
    '-': [False, True, False, True],
    'F': [False, True, True, False],
    '7': [False, False, True, True],
    'L': [True, True, False, False],
    'J': [True, False, False, True],
    '#': [False, False, False, False],
}
for i in range(w):
    m[i+1][1][0] = False
    m[i+1][-2][2] = False
for i in range(h):
    m[1][i+1][3] = False
    m[-2][i+1][1] = False
opp = lambda x: (x+2)%4
def setdir(x,y,d,v):
    m[x][y][d] = v
    m[x+dirs[d][0]][y+dirs[d][1]][opp(d)] = v
solved = {}
for y,l in enumerate(inp):
    for x,c in enumerate(l):
        if c == '.': continue
        solved[(x+1,y+1)] = c
        for d,v in enumerate(T[c]):
            setdir(x+1,y+1,d,v)



queue = list()
solvable = lambda x,y: (x,y) not in solved.keys() and (x,y) not in queue and \
    (len([a for a in m[x][y] if a == False])==2 or len([a for a in m[x][y] if a == True])==2)

for x in range(1,w+2):
    for y in range(1,h+2):
        if solvable(x,y):
            queue.append((x,y))
T.pop('#')
def solve(x,y):
    for trace,diag in T.items():
        sames = [a for a,b in zip(diag,m[x][y]) if a==b]
        if sames.count(True) == 2 or sames.count(False) == 2:
            solved[(x,y)] = trace
            for d,v in enumerate(T[trace]):
                setdir(x,y,d,v)
                if solvable(x+dirs[d][0],y+dirs[d][1]):
                    queue.append((x+dirs[d][0],y+dirs[d][1]))

while(queue):
    solve(*queue.pop())

P = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

print(sum([P[c]*((x-1)*1000+(y-1)+1) for (x,y),c in solved.items() if c in P.keys()]))



# part 2


tunnels = {}
def process_tunnels(x,y,i):
    if (x,y) in tunnels.keys(): return False
    if (x,y) not in solved.keys(): return False
    if inp[y-1][x-1] == '#': return False
    frontier = [(x,y)]
    while frontier:
        x,y = frontier.pop()
        if (x,y) in tunnels.keys(): continue
        if (x,y) not in solved.keys(): continue
        tunnels[(x,y)] = i
        for d,(dx,dy) in enumerate(dirs):
            if m[x][y][d]:
                frontier.append((x+dx,y+dy))
                if (x+dx,y+dy) not in solved:
                    tunnels[(x+dx,y+dy)] = i
    return True

def update_m(x,y):
    if (x,y) in solved.keys(): return
    solve(x,y)
    if (x,y) not in tunnels.keys(): return
    id = tunnels[(x,y)]
    for d,(dx,dy) in enumerate(dirs):
        ncoord = (x+dx,y+dy)
        if ncoord in tunnels.keys() and ncoord not in solved and tunnels[ncoord] == id:
            setdir(x,y,d,False)


id = 1
while id != 2:
    change = False
    tunnels = {}
    id = 1
    for y in range(1,h+1):
        for x in range(1,w+1):
            if(process_tunnels(x,y,id)): id += 1

    for y in range(1,h+1):
        for x in range(1,w+1):
            update_m(x,y)
        
        
print(sum([P[c]*((x-1)*1000+(y-1)+1) for (x,y),c in solved.items() if c in P.keys()]))


# DEBUG

def printmap():
    print(f"{len(solved)}/{w*h}")
    for y in range(h):
        for x in range(w):
            print(solved[(x+1,y+1)] if (x+1,y+1) in solved.keys() else '.',end="")
        print()
def printmap2():
    print(f"{len(solved)}/{w*h}")
    for y in range(h):
        for x in range(w):
            c1 = '^' if m[x+1][y+1][0] else ('v' if m[x+1][y+1][2] else ' ')
            c2 = '>' if m[x+1][y+1][1] else ('<' if m[x+1][y+1][3] else ' ')
            c3 = ' '
            if (x+1,y+1) in tunnels.keys() and (x+1,y+1) not in solved:
                c3 = c1 if c1 != ' ' else c2
            print(f"{tunnels[(x+1,y+1)]:02}{c3}" if (x+1,y+1) in tunnels.keys() else f'{c1}{c2}{c3}',end="")
        print()
#printmap()
#printmap2()    
#print("-----------")