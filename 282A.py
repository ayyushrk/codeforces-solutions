n=int(input())
a=0
for i in range(n):
    s=input()
    if s in "++X++":
        a+=1
    elif s in "--X--":
        a-=1
print(a)
