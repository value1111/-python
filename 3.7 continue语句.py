for i in range(40):
    if i%3==0 or i%10==3 or i//10==3:
        continue          #跳过本次循环，后面的符合要求的执行
        print(i,end=' ')