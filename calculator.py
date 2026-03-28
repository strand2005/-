# 简易计算器
print("===== 简易计算器 =====")

# 接收用户输入
num1 = float(input("请输入第一个数字："))  #num1=数字1
operator = input("请输入运算符(+ - * / % ** //)：")  #operator.算符
num2 = float(input("请输入第二个数字："))  #num2=数字2

result = 0  #result.结果

# 判断运算符并计算  elif.否则  else.其他
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "%":
    result = num1 % num2
elif operator == "**":
    result = num1 ** num2
elif operator == "//":
    result = num1 // num2
elif operator == "/":
    if num2 == 0:
        print("错误：除数不能为0")
    else:
        result = num1 / num2
else:
    print("错误：不支持的运算符")

# 输出结果
if operator in "+-*/%**//" and num2 != 0:
    print(f"结果：{num1} {operator} {num2} = {result}")

print("===== 计算结束 =====")
