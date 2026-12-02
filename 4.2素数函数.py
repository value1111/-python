# def is_prime(n):
#     if n<2:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#         else:
#             return True

# if __name__ == '__main__':
# num=int(input())
# print(is_prime(num))

def is_prime(n):
    """定义判断素数的函数，传入一个整数n ，判定n是否为素数，n为素数返回True，否则返回False.
    可以缩小遍历范围为从 2 到 n的平方根，以减少判定次数，提高效率。
    """
    if n < 2:              # 0 和 1 以及负数都不是素数
        return False       # False为假，此值返回给调用函数之处
    for i in range(2, n):  # 遍历从 2 到 n-1的数字，可换为 for i in range(2, int(n ** 0.5) + 1):提高效率
        if n % i == 0:     # 当存在能被整除的数时，不是素数
            return False   # False为假，此值返回给调用函数之处
    else:                  # 与 for 子句匹配，i == 2时也进入此语句块
        return True        # True为真，代表 n 是素数
# PEP8规范建议函数与主程序语句之间用 2 个空行分隔
if __name__ == '__main__':
    num = int(input())     # 输入一个正整数
    print(is_prime(num))   # 输出素数函数判定结果
