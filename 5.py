# 逐个输入三个实数
try:
    num1 = float(input("请输入第一个实数："))
    num2 = float(input("请输入第二个实数："))
    num3 = float(input("请输入第三个实数："))

    # 逐步比较找最小值
    min_num = num1
    if num2 < min_num:
        min_num = num2
    if num3 < min_num:
        min_num = num3

    print(f"最小值是：{min_num}")
except ValueError:
    print("请输入有效的实数！")