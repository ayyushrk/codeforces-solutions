n=int(input())
l=[]
f=[]
for i in range(n):
    l.append(input())

for i in l:
    if len(i)>10:
        s=""
        s+=i[0]
        s+=str(len(i[1:-1]))
        s+=i[-1]
        f.append(s)
    else:
        f.append(i)
for i in f:
	print(i)
