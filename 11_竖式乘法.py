# 给定两个整数a和b，以列竖式的形式打印出它们的乘法过程，包括部分积和最终结果，

def print_vertical_multiplication(a: int, b: int):
    # 转为字符串（包含可能的负号）
    a_str = str(a)
    b_str = str(b)

    # 计算最终乘积
    result = a * b
    result_str = str(result)

    # 计算部分积（从最低位开始）
    partials = []
    for i, digit in enumerate(reversed(b_str)):
        if digit == '-':
            continue  # 跳过负号
        partials.append(str(a * int(digit)) + (' ' * i))

    # 宽度对齐
    width = max(len(a_str), len(b_str) + 1, len(result_str), len(max(partials, key=len)))

    # 输出竖式
    print(a_str.rjust(width))
    print("x" + b_str.rjust(width - 1))
    print("-" * width)

    # 输出部分积
    for p in partials:
        print(p.rjust(width))

    # 输出最终结果
    if len(partials) > 1:
        print("-" * width)
        print(result_str.rjust(width))


# 示例
print_vertical_multiplication(123, 45)
