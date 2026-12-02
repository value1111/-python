import math
a = float(input("请输入区间左端点a: "))
b = float(input("请输入区间右端点b: "))
n = int(input("请输入分段数n: "))
dx = (b - a) / n
area = 0.0
for i in range(n):
    x1 = a + i * dx
    x2 = a + (i+1) * dx
    area += (math.sin(x1) + math.sin(x2)) * dx / 2
print(f"近似面积为: {area:.6f}")