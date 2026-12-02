epsilon = float(input("请输入临界值ε: "))
e = 1.0
term = 1.0  # 初始项为1/0! = 1
k = 1
while True:
    term /= k  # 计算1/k!（前一项是1/(k-1)!，除以k得到1/k!）
    e += term
    if term < epsilon:
        break
    k += 1
print(f"e的近似值为: {e:.6f}")
