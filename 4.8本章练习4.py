def move(n, A, B, C):
    if n == 1:
        # 只有一个盘子时，直接从A移到C
        print(f"{A} -> {C}")
    else:
        # 将n-1个盘子从A移到B，借助C
        move(n - 1, A, C, B)
        # 将第n个盘子从A移到C
        print(f"{A} -> {C}")
        # 将n-1个盘子从B移到C，借助A
        move(n - 1, B, A, C)

# 测试示例，输入2个盘子的情况
move(2, 'A', 'B', 'C')
# 输出
# A -> B
# A -> C
# B -> C
#
#
