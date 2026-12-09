from math import sqrt, ceil
def find_index(x,l):
    N = ceil(sqrt(2*(x-l))-0.5)
    return find_index(i,l) if (i:=N + (N+1)*N//2+l - x) > l else i-1
psw,start,length,p2 = [x[:-1].split(" ")[-1] for x in open('in/08.txt').readlines()]+[100000000000000]
print("".join([psw[find_index(i,len(psw))] for i in range(int(start),int(start)+int(length))]))
print("".join([psw[find_index(i,len(psw))] for i in range(int(start)+p2,int(start)+p2+int(length))]))