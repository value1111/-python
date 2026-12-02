# #已知一个有数字列表 list1 = [10, 23, 45, 67, 91](从小到大排序)， 输入 50，将输入的数字插入列表中，要求插入后列表仍然保持从小到大排序的关系。
# list1=[10,23,45,67,91]
# a=50
# insert_index=0
# for i in range(len(list1)):
#     if list1[i]>a:
#         insert_index=i
#         break
#     else:
#         insert_index=len(list1)
#         list1.insert(insert_index,a)
#         print(list1)
# 定义有序列表
list1 = [10, 23, 45, 67, 91]
# 要插入的数字
a = 50

# 查找插入位置
insert_index = 0
for i in range(len(list1)):
    if list1[i] > a:
        insert_index = i
        break
else:  # 若所有元素都小于num，插入到列表末尾
    insert_index = len(list1)

# 插入数字
list1.insert(insert_index, a)
# 输出结果
print("插入后的有序列表：", list1)