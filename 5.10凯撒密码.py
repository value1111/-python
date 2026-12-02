import string
plaintext=input()
num=int(input())
lower=string.ascii_lowercase
upper=string.ascii_uppercase
before=string.ascii_letters
after=lower[num:]+lower[:num]+upper[num:]+upper[:num]
table=''.maketrans(before,after)
print(plaintext.translate(table))