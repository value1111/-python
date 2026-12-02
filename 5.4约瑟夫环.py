Is=list(range(1,12))    #构造一个元素为1到11的列表
while len(Is)>=3:             #列表元素大于等于三时，去掉第三个元素
    print(Is[2],end=' ')
    Is=Is[3:]+Is[:2]
    print(Is)
