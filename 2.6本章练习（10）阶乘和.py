n = int(input())

sum_fact = 0
current_fact = 1  # 用于存储当前数的阶乘

for i in range(1, n+1):
    current_fact *= i  # 递推计算阶乘，比每次重新计算更高效
    sum_fact += current_fact

print(sum_fact)