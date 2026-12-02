# 获取用户输入的整数
num_input = input("请输入一个整数：")

try:
    num = int(num_input)
    # 判断是否为负数
    is_negative = num < 0
    # 取绝对值转为字符串，方便逆序
    num_str = str(abs(num))
    # 字符串逆序
    reversed_str = num_str[::-1]
    # 转为整数去除前导0
    reversed_num = int(reversed_str)
    # 恢复负号（若原数为负）
    if is_negative:
        reversed_num = -reversed_num
    # 输出结果
    print(f"逆序后的数字：{reversed_num}")
except ValueError:
    print("输入错误，请输入合法的整数！")