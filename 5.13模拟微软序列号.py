import random
from selectors import SelectSelector

keySn=''
code='BCEFGHJKMPQRTVWXY2346789'
for i in range(5):
    s=''
    for j in range(5):
        s=s+random.choice(code)
        if i ==0:
            keySn=keySn+s
        else:
            keySn+keySn+'-'+s
        print(keySn)