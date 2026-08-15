tot=int(input())
res=[]
for i in range(tot):
	n=int(input())
	e=list(input())
	g=list(input())
	j=0
	c=0
	for i in range(n):
		if g[j]=="1":
			if j-1>=0 and e[j-1]=="1":
				c+=1
				e[j-1]="2"
			elif e[j]=='0':
				c+=1
				e[j]="2"
			elif j+1<n and e[j+1]=="1":
				c+=1
				e[j+1]="2"
		j+=1
	res.append(c)
for i in res:
	print(i)
