def is_leap_year(year):
    # 先判断是否为整数，非整数直接返回False
    if not isinstance(year, int):
        return False
    # 闰年判定逻辑
    if (year % 4 == 0 and year % 100 != 0) or (year % 4 == 0 and year % 400 == 0):
        return True
    else:
        return False

# 测试函数
try:
    input_year = int(input("请输入一个年份："))
    result = is_leap_year(input_year)
    print(f"{input_year}年是闰年吗？{result}")
except ValueError:
    print("输入的不是有效年份，请输入整数！")