numbers = list(map(int, input().split()))
number = int(input())

count = numbers.count(number)
if count > 0:
    print('True')
else:
    print('False')