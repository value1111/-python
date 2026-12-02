id_number=input()
if len(id_number)==18:
    year=id_number[6:10]
    month=id_number[10:12]
    day=id_number[12:14]
    meal=id_number[16:17]
    if int(meal)%2==1:
        meal='男'
    else:
        meal=('女')
    print(f'出生于{year}年{month}月{day}日性别{meal}')
else:print('输入的身份位数错误')