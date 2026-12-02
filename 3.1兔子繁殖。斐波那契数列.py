n=int(input())
a=1
b=1
for i in range(n):
    print(a,end=' ')
    a,b=b,a+b


# a= 1
# b = 2
#
# a = b            # 此时a被更新为2（原b的值）
# b = a + b        # 此时a是新值2，b是2 + 2 = 4
#                  # 最终a=2，b=4
#
#
# a = 1
# b = 2
#
# a, b = b, a + b   # 先计算右侧：b=2，a+b=1+2=3 → 再同时赋值：a=2，b=3
#                  # 最终a=2，b=3
