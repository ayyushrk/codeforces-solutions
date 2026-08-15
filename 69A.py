n=int(input())
s,t,u=0,0,0
for i in range(n):
	x,y,z=map(int,input().split())
	s+=x
	t+=y
	u+=z
if s==0 and t==0 and u==0 :
	print("YES")
else:
	print("NO")'
