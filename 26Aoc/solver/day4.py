def process_barcode(bar):
    for repet in range(len(set(bar)) - ('?' in bar),len(bar)+1):
        fail = False
        instructs = {}
        for idx,x in enumerate(bar):
            if x == '?': continue
            if (r:=instructs.get(idx%repet,0)) != x and r!=0:
                fail = True
                break
            instructs[idx%repet] = x
        if not fail:
            return max(repet,1)
    
print(sum(process_barcode(b[:-1]) for b in open('in/04.txt').readlines()))
print(process_barcode("".join([b[:-1] for b in open('in/04.txt').readlines()])))