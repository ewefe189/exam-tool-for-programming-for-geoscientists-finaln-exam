import matplotlib.pyplot as plt
import numpy as np

# 生成数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# 创建画布
plt.figure(figsize=(8, 5))

# 绘图，设置 label 用于图例
plt.plot(x, y1, label="sin(x)", color="#1f77b4")
plt.plot(x, y2, label="cos(x)", color="#ff7f0e")

# 图例
plt.legend(loc="best")

# 坐标轴与标题
plt.xlabel("x")
plt.ylabel("y")
plt.title("Sin & Cos Curve with Legend")
plt.grid(True, alpha=0.3)

plt.show()
