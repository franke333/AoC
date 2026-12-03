i = open("in/03.txt").readlines()
ai = [set([idc for idc,c in enumerate(l) if c=='#']) for l in i]
s = len([0 for r,l in enumerate(ai) for c in l for cc in l if cc > c and (rr:=r+cc-c) < len(ai) and c in ai[rr] and cc in ai[rr]])
aai = set([(r,c) for r,x in enumerate(ai) for c in x])
rs = len([0 for r,c in aai for rr,cc in aai if rr>r and cc>c and (r-(cc-c),c+(rr-r)) in aai and (rr-(cc-c),cc+(rr-r)) in aai])
print(s,rs+s)