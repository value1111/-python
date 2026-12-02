# 获取用户输入的32位二进制IP地址
binary_ip = input("请输入32位二进制IP地址：").strip()

# 输入合法性校验
if len(binary_ip) != 32:
    print("错误：输入必须是32位二进制字符串")
else:
    # 按每8位分割为4段
    ip_segments = [
        binary_ip[0:8],
        binary_ip[24:32]
    ]

    # 二进制转十进制
    decimal_segments = [str(int(segment, 2)) for segment in ip_segments]

    # 拼接为十进制IP格式
    decimal_ip = ".".join(decimal_segments)

    # 输出结果
    print("十进制IP地址：", decimal_ip)
