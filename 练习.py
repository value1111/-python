import string
s=fdasfaAFSAFDSAVDA(*&^%%5'
lette,digits,other=0,0,0
for i in s:
    if i in string.ascii_letters:
        lette = lette+1
    elif i in string.digits:
        digits = digits +1
    else:
        other = other+1
print(lette,digits,other)
