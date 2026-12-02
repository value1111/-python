def binary_to_ipv4(bin_str):
    # 检查二进制字符串长度是否为32位
    if len(bin_str) != 32:
        return "data error"
    # 检查是否只包含0和1
    for char in bin_str:
        if char not in ['0', '1']:
            return "data error"
    # 分割为4个8位段并转换为十进制
    ip_segments = []
    for i in range(4):
        # 截取8位二进制子串
        segment_bin = bin_str[i*8 : (i+1)*8]
        # 转换为十进制
        segment_dec = int(segment_bin, 2)
        ip_segments.append(str(segment_dec))
    # 拼接成IPv4地址
    return '.'.join(ip_segments)

# 获取用户输入
binary_input = input("请输入32位二进制数：")
# 调用函数并输出结果
print(binary_to_ipv4(binary_input))