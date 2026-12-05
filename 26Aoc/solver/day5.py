def get_butt(x):
    match x[0]:
        case '*': return lambda n: n*int(x[1])
        case '/': return lambda n: int(n/int(x[1]))
        case 'o': return lambda n: int(oct(n)[2:])
        case 'b': return lambda n: int(n/10)
        case _:   return (lambda n: n*10+int(x[0])) if len(x) == 1 else lambda n: int(str(n).replace(x[0],x[3]))
            
buttons = [get_butt(x[1:-1]) for x in open("in/05.txt").read().split(' ')]
possibles = set()
newest = set([0])
p1 = 0
while newest:
    possibles.update(newest := set([r for b in buttons for n in newest if (r:=b(n)) < 10000 and r not in possibles]))
    if((p1:=p1+1) == 3): print(sum(possibles)) 
print(sum(possibles))