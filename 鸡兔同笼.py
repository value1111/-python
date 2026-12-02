to=int(input())
jiao=int(input())
ji=(4*to-jiao)//2
tu=to-ji
if(2*ji+4*tu==jiao)and(ji>=0)and(tu>=0):
    print(f'有{ji}只鸡，{tu}只兔')
else:
    print("Data Error!")