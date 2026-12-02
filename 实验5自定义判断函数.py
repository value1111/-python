def is_float(s):
    """接收一个字符串s，若s可以转换为浮点数则返回True，否则返回False"""
    try:
        float(s)
        return True
    except:
        return False

a=input()
print(is_float(a))