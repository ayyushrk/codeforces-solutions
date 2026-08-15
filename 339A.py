n=input()
l=[]
for i in n:
	if i!="+":
		l.append(i)
l.sort()
f=""
for i in range(len(l)):
	f+=l[i]
	if i!=len(l)-1:
		f+="+"
print(f)
