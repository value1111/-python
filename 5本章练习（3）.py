import string

# 获取用户输入的英文句子
sentence = input("请输入包含标点的英文句子：")

# 去除句子中的所有标点符号
translator = str.maketrans("", "", string.punctuation)
clean_sentence = sentence.translate(translator)

# 按空格分割成单词列表，并过滤空字符串（处理连续空格的情况）
words = [word for word in clean_sentence.split() if word]

# 统计并输出单词数
print(f"句子中的单词个数：{len(words)}")