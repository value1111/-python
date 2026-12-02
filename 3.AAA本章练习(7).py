mileage = int(input("请输入乘车里程(整数km): "))
wait_time = int(input("请输入等待时间(分钟): "))

# 计算里程费
if mileage <= 3:
    fee_mile = 13
elif 3 < mileage <= 15:
    fee_mile = 13 + (mileage - 3) * 2.3
else:
    fee_mile = 13 + (15 - 3) * 2.3 + (mileage - 15) * 2.3 * 1.5

# 计算等待费
fee_wait = wait_time * 1

# 总车费
total_fee = fee_mile + fee_wait
print(f"总车费为: {total_fee:.2f}元")