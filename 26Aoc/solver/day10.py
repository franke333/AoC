inp = open('in/10.txt').readlines()

mult = 1
dirs = [(0,-1),(1,0),(0,1),(-1,0)] # U, R, D, L

while inp:
    m = []
    while inp[0] != '\n':
        m.append(inp.pop(0)[:-1])
    inp.pop(0)
    p = {}
    queue = [(x,y,0) for y,l in enumerate(m) for x,c in enumerate(l) if c == 'S']
    while queue:
        x,y,dist = queue.pop(0)
        if (x,y) in p.keys(): continue
        p[(x,y)] = dist
        for dx,dy in dirs:
            if m[y+dy][x+dx] != '#':
                queue.append((x+dx,y+dy,dist+1))
    #mult *= sum([p[(x,y)] for x,y in p.keys() if m[y][x] == '@'])
    states = {}
    queue = [[0,0,[(x,y) for y,l in enumerate(m) for x,c in enumerate(l) if c == '@']]]
    T = tuple([(x,y) for y,l in enumerate(m) for x,c in enumerate(l) if c == 'S'])
    print(T)
    while T not in states:
        f,g,state = queue.pop(queue.index(min(queue,key= lambda q: q[0])))
        #print(f,g,state)
        state = tuple(state)
        if state in states.keys(): continue
        states[state] = g
        for dx,dy in dirs:
            newstates = []
            for x,y in state:
                if m[y+dy][x+dx] != '#':
                    newstates.append((x+dx,y+dy))
                else:
                    newstates.append((x,y))
            newstates = tuple(newstates)
            if newstates == state: continue

            h = max([p[(x,y)] for x,y in newstates])
            queue.append([h+1+g,g+1,newstates])
    mult *= states[T]
print(mult)


