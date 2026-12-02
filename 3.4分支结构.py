score=int(input())
if score >100 or score<0:
    print('Data error')
elif score >=90:
    print('A')
elif score >=80:
    print('B')
elif score >=70:
    print('C')
else:
    print('E')