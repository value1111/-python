#创建列表alist，元素为整数1-10，输出列表alist索引值为5的元素，并在alist后面添加列表ls = [11,12,13,14],输出结果。
alist=list(range(1,11))
print(alist[5])   # 输出列表alist索引值为5的元素是6
Is=[11,12,13,14]
alist.extend(Is)
print(alist)
#结果6
#结果 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
