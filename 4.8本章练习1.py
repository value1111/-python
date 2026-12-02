def sqrt_binary(n, precision):
    # 初始化区间
    left = 0.0
    right = n + 0.25
    # 二分法循环
    while right - left > precision:
        mid = (left + right) / 2
        mid_square = mid * mid
        if mid_square < n:
            left = mid
        else:
            right = mid
    # 返回区间中点作为近似平方根
    return (left + right) / 2

# 输入实数n和精度
input_str = input()
n_str, precision_str = input_str.split(',')
n = float(n_str)
precision = float(precision_str)

# 调用自定义函数计算平方根
my_sqrt = sqrt_binary(n, precision)
# 使用math库计算平方根
import math
math_sqrt = math.sqrt(n)

# 输出结果，保留8位小数
print("自定义二分法计算的平方根：{:.8f}".format(my_sqrt))
print("math库计算的平方根：{:.8f}".format(math_sqrt))


###输入9,3
# 输出
# 自定义二分法计算的平方根：3.46875000
# math库计算的平方根：3.00000000