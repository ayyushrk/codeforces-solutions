lim=int(input())
res=[]
for i in range(lim):
	n,m=map(int,input().split())
	l=list(map(int,input().split()))
	l.sort()

	k=0
	s=True
	for i in range(0,n-1,2):
		if abs(l[i+1]-l[i])>m:
			s=False
			break
	if s:
		res.append("YES")
	else:
		res.append("NO")
for i in res:
	print(i+"\n")
