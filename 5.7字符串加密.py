letter='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
alter_letter='EFGHIJKLMNOPQRSTUVWXYZABCD'
plaincode=input()
ciphertext=''
for c in plaincode:
    n=letter.find(c)
    if n==-1:
        ciphertext=ciphertext+c
    else:
        ciphertext=ciphertext+alter_letter[n]
        print(ciphertext)
