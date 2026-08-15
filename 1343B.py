r = []
m = int(input())

for i in range(m):
    n, d = map(int, input().split())
    a = list(map(int, input().split()))
    a.sort()
    
    flag = True
    for j in range(n // 2):
        if abs(a[j] - a[j + n // 2]) > d:
            flag = False
            break
            
    r.append("YES" if flag else "NO")

print("\n".join(r))

