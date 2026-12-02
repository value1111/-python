# 获取手机号码
phone_num = input("请输入手机号码：")
# 遍历每个字符，竖排打印9次（每个字符后加两个制表符）
for char in phone_num:
    print(char + "\t\t" * 9)