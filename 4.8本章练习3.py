def add(a,b):
    return a + b
# 减法函数
def subtract(a, b):
    return a - b
# 乘法函数
def multiply(a, b):
    return a * b
# 除法函数（处理除数为0的情况）
def divide(a, b):
    if b == 0:
        return "除数不能为0"
    return a / b

# 获取用户输入
a = float(input("请输入第一个数: "))
operator = input("请输入运算符(+, -, *, /): ")
b = float(input("请输入第二个数: "))

# 根据运算符调用相应函数
if operator == '+':
    result = add(a, b)
elif operator == '-':
    result = subtract(a, b)
elif operator == '*':
    result = multiply(a, b)
elif operator == '/':
    result = divide(a, b)
else:
    result = "无效的运算符"

print("结果: ", result)

# 请输入第一个数: 7
# 请输入运算符(+, -, *, /): *
# 请输入第二个数: 2
# 结果:  14.0
