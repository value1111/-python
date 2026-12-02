def newton_sqrt(n, precision=1e-8):
    # 初始值设为n，也可设为其他合理值
    x = n
    while True:
        # 牛顿迭代公式
        new_x = (x + n / x) / 2
        # 判断是否达到精度要求
        if abs(new_x - x) < precision:
            return new_x
        x = new_x