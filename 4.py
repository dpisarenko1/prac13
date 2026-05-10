set1 = set(input().split())
set2 = set(input().split())
num = int(input())
if num in (set1 & set2):
    print('YES')
else:
    print('NO')