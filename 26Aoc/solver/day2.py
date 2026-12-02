m = {(x,y): (idy-idx if idx < idy else idy-idx+6) for idx,x in enumerate("roygbv") for idy,y in enumerate("roygbv")}
i = open('in/02.txt').read()
print(sum(m[(a,b)] for a,b in zip('r'+i,i)))
counter = {c: i.count(c) for c in "roybgv"}
best_i = "".join(["".join([c for _ in range(counter.get(c,0))]) for c in "rvbgyo"])
print(sum(m[(a,b)] for a,b in zip('r'+best_i,best_i)))