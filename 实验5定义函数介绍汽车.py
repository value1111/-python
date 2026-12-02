def car_fan(year,model,brand='宝马'):
    return f'这是一辆{year}年生产，型号是{model}的{brand}牌汽车。'

Year=input()
Model=input()
print(car_fan(Year,model=Model))      #只输入年份和型号是品牌是宝马