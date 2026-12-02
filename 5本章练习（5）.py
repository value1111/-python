# 定义函数查找符合条件的回文数
def get_palindromes(target_sum):
    palindrome_list = []
    # 查找5位回文数
    for a in range(1, 10):
        for b in range(10):
            for x in range(10):
                current_sum = 2 * a + 2 * b + x
                if current_sum == target_sum:
                    num = 10000 * a + 1000 * b + 100 * x + 10 * b + a
                    palindrome_list.append(num)
    # 查找6位回文数
    for a in range(1, 10):
        for b in range(10):
            for c in range(10):
                current_sum = 2 * a + 2 * b + 2 * c
                if current_sum == target_sum:
                    num = 100000 * a + 10000 * b + 1000 * c + 100 * c + 10 * b + a
                    palindrome_list.append(num)
    # 对结果排序
    palindrome_list.sort()
    return palindrome_list

# 主程序逻辑
while True:
    try:
        n = int(input("请输入一个正整数n（1≤n≤54）："))
        if 1 <= n <= 54:
            result = get_palindromes(n)
            if result:
                print(" ".join(map(str, result)))
            else:
                print("无满足条件的数！")
            break
        else:
            print("输入错误，请重新输入！")
    except ValueError:
        print("输入错误，请重新输入！")