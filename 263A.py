l=[]
for i in range(5):
	m=list(map(int,input().split()))
	l.append(m)
row,col=0,0
for i in range(5):
	for j in range(5):
		if l[i][j]==1:
			row,col=i,j
print(abs(row - 2) + abs(col - 2))
