n=int(input())
l=list(map(int,input().split()))
m=[]
m1=[]
m2=[]
for i in l:
	m.append(l[i-1])
for i in m:
	m1.append(l[i-1])
found = False
for i in range(len(l)):
	if m1[i]==i+1:
		found=True
		break
if found:
	print("YES")
else:
	print("NO")
