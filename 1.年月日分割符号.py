# 获取年、月、日的输入（转换为整数后，格式化为两位字符串，不足补0）
year = input().strip()
month = input().strip().zfill(2)
day = input().strip().zfill(2)

# 1. 空格分隔的年月日
print(f"{year} {month} {day}")
# 2. 连字符“-”分隔的年-月-日
print(f"{year}-{month}-{day}")
# 3. 斜线“/”分隔的年/月/日
print(f"{year}/{month}/{day}")
# 4. 逗号“,”分隔的月,日,年
print(f"{month},{day},{year}")
# 5. str.format()格式输出“年-月-日”
print("{}年{}月{}日".format(year, month, day))
# 6. 字符串拼接输出“年-月-日”
print(year + "年" + month + "月" + day + "日")
