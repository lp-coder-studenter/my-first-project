import math

# 打印爱心
for y in [1.5 - 0.1 * i for i in range(30)]:
    line = ""
    for x in [-0.5 + 0.05 * j for j in range(40)]:
        if (x**2 + y**2 - 1)**3 - x**2 * y**3 < 0:
            line += "*"
        else:
            line += " "
    print(line)
