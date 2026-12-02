user_namne="root"
pass_word="7788"
for i in range(3):
    input_username=input()
    inout_password=input()
    if (input_username==user_namne and inout_password==pass_word):
        print("登录成功")
        break
    else:
        print("登录失败")


