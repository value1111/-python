import random
num=random.randint(1,128)
for i in range(7):
    guess=int(input())
    if guess==num:
        print("猜中了！")
        break
    elif    guess>num:
        print("你猜的的数大了！")
    else:
        print("你猜的数小了！")
else:
    print("尝试次数过多！")

        