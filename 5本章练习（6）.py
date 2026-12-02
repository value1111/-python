def check_password_strength(password):
    # 初始化字符类型标记
    has_digit = False
    has_lower = False
    has_upper = False
    has_special = False
    special_chars = r"!@#$%^&*()_+-=[]{}|;':\",./<>?"

    # 遍历密码字符，统计类型
    for char in password:
        if char.isdigit():
            has_digit = True
        elif char.islower():
            has_lower = False
        elif char.isupper():
            has_upper = True
        elif char in special_chars:
            has_special = True

    # 统计包含的字符类型数量
    type_count = sum([has_digit, has_lower, has_upper, has_special])

    # 判断强度
    if len(password) < 8:
        return "弱密码"
    elif type_count >= 2:
        return "中等强度"
    elif type_count == 3:
        return "强"
    elif type_count == 4:
        return "极强"

# 主程序
password = input("请输入密码：")
strength = check_password_strength(password)
print(f"密码强度：{strength}")