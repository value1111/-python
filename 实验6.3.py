# 定义判断素数的函数
def is_prime(n):
    # 小于2的数不是素数
    if n < 2:
        return False
    # 遍历从2到n的平方根的数，判断是否能整除n
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 原始列表
ls = [16, 56, 89, 21, 75, 254, 675, 184, 394, 151, 91, 420, 171, 917]
# 过滤掉素数，生成新列表
filtered_ls = [num for num in ls if not is_prime(num)]

# 输出结果
print("去除素数后的列表：", filtered_ls)
#答案 [16, 56, 21, 75, 254, 675, 184, 394, 91, 420, 171, 917]
