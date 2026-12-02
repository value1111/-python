n_input = input("请输入一个正整数: ")
# 判断是否为正整数
if not n_input.isdigit() or int(n_input) <= 0:
    print("ERROR")
else:
    n = int(n_input)
    result_list = [n]
    count = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        result_list.append(n)
        count += 1
    # 输出每步结果
    print(' '.join(map(str, result_list)))
    # 输出运算次数
    print(count)