def temperature_conversion(s):
    """接收一个字符串s，若s是以'c'或'C'结尾的摄氏度，将其转换为华氏度；
    若s是以'f'或'F'结尾的华氏度，将其转换为摄氏度.
    """
    # 提取温度数值和单位
    unit = s[-1].upper()  # 统一转换为大写字母判断单位
    temp_str = s[:-1]  # 提取数值部分字符串
    temp = float(temp_str)  # 转换为浮点数

    if unit == 'C':
        # 摄氏度转华氏度
        result = temp * 1.8 + 32
        return f"{result:.1f}F"
    elif unit == 'F':
        # 华氏度转摄氏度
        result = (temp - 32) / 1.8
        return f"{result:.1f}C"
    else:
        # 理论上不会走到这里，因为输入格式保证以C/c/F/f结尾
        return "输入格式错误"


if __name__ == "__main__":
    # 测试数据1
    print(temperature_conversion("102F"))  # 输出：38.9C
    # 测试数据2
    print(temperature_conversion("36C"))  # 输出：96.8F