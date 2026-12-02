temperature=input()
if temperature[-1] in 'Ff':
    C=(float(temperature[:-1])-32)/1.8
    print("{:.2f}C".format(C))
elif temperature[-1] in 'Cc':
    F=1.8*float(temperature[:-1])+32
    print("{:.2f}F".format(F))
else:print('Data erroe!')