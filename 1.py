def power(x,n):

    result=1

    for i in range(n):

        result=result*x

    return result

input_str=input("输入2个非负整数x和n(用空格分隔): ")

x,n=map(int,input_str.split())

print(f"{x}的{n}次方是：{power(x,n)}")

