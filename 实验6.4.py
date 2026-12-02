def calculate_stats():
    # 获取用户输入并分割成字符串列表
    input_str = input("请输入一组数，用空格分隔：")
    str_list = input_str.split()

    # 转换为数字列表并处理输入异常
    num_list = []
    for s in str_list:
        try:
            num = float(s)  # 支持整数和小数输入
            num_list.append(num)
        except ValueError:
            print(f"警告：'{s}' 不是有效数字，已忽略该输入")

    # 检查是否有有效数字
    if not num_list:
        print("没有输入有效数字，无法计算统计量！")
        return

    # 计算统计量
    total = sum(num_list)
    max_num = max(num_list)
    min_num = min(num_list)
    average = total / len(num_list)

    # 输出结果
    print("\n计算结果：")
    print(f"输入的数列表：{num_list}")
    print(f"总和：{total}")
    print(f"最大值：{max_num}")
    print(f"最小值：{min_num}")
    print(f"平均值：{average:.2f}")  # 平均值保留两位小数


# 调用函数执行程序
calculate_stats()
#请输入一组数，用空格分隔：45 91 78 45
# 计算结果：
# 输入的数列表：[45.0, 91.0, 78.0, 45.0]
# 总和：259.0
# 最大值：91.0
# 最小值：45.0
# 平均值：64.75
