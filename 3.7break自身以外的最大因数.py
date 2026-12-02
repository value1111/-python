num=int(input())                 #输入一个整数，例如100
for i in range(num-1,0,-1):      #小于num且大于1的整数
    if num%i==0:                   #
        print(i)
        break