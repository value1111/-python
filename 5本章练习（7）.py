# 构建月份全拼与缩写的映射（全拼转小写，方便匹配）
month_map = {
    "january": "Jan.",
    "february": "Feb.",
    "march": "Mar.",
    "april": "Apr.",
    "may": "May.",
    "june": "Jun.",
    "july": "Jul.",
    "august": "Aug.",
    "september": "Sep.",
    "october": "Oct.",
    "november": "Nov.",
    "december": "Dec."
}

# 主程序
input_word = input("请输入月份单词：").strip().lower()
if input_word in month_map:
    print(f"对应的缩写：{month_map[input_word]}")
else:
    print("拼写错误")