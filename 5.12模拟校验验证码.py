import random
import string
code=random.sample(string.ascii_letters+string.digits,6)
print(code)
vcode=''.join(code).upper()
print(vcode)
check_code=input().upper()
if check_code==vcode:
    print('验证码正确')
else:
    print('验证码错误')
