n = int(input("请输入月份数: "))
if n <= 2:
    total = 1
else:
    a, b = 1, 1  # 第1、2个月的数量
    for _ in range(3, n+1):
        a, b = b, a + b
    total = b
print(f"第{n}个月的兔子总数为: {total}对")