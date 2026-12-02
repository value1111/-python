# 获取用户输入
M = int(input())
N = int(input())

# 计算最大公约数（GCD）
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
gcd_val = gcd(M, N)

# 计算最小公倍数（LCM）：两数乘积除以最大公约数
lcm_val = M * N // gcd_val

# 输出结果
print(gcd_val, lcm_val)