n=int(input())
for i in range(n):
	m=int(input())
	l=list(map(int,input().split()))
	if sum(l)%n==0:
		print("YES")
	else:
		print("NO")
