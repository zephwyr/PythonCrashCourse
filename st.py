def buycar(money, *options):
    print(f"我想买一辆{money}万车，品牌颜色分别是：")
    for option in options:
        print(f"{option}")

def cat_info(name, age, **info):
    print(f"猫的名字是{name}，年龄是{age}岁，其他信息如下：")
    for key, value in info.items():
        print(f"{key}: {value}")