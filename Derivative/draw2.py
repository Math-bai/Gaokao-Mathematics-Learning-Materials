import numpy as np
import matplotlib.pyplot as plt

# 基础配置（避免负号乱码）
plt.rcParams['axes.unicode_minus'] = False

# 1. 生成数据
x = np.linspace(-3, 3, 1000)
y_exp = np.exp(x)    # e^x
y_linear = x + 1     # x+1

# 2. 创建画布（1:1比例）
fig, ax = plt.subplots(figsize=(8, 8))

# 3. 核心：绘制显式的x轴和y轴（覆盖默认的axes样式）
# 绘制x轴（y=0）
ax.axhline(y=0, color='black', linewidth=2, zorder=1)
# 绘制y轴（x=0）
ax.axvline(x=0, color='black', linewidth=2, zorder=1)

# 4. 绘制函数曲线（层级高于坐标轴）
ax.plot(x, y_exp, color='#FF6B6B', linewidth=3, label=r'$y = e^x$', zorder=3)
ax.plot(x, y_linear, color='#4ECDC4', linewidth=3, label=r'$y = x + 1$', zorder=2)

# 5. 标注核心特征
# 切点(0,1)
ax.scatter([0], [1], color='black', s=100, edgecolor='white', zorder=5)
ax.annotate(r'(0, 1)', xy=(0, 1), xytext=(0.5, 1.5), fontsize=12,
            arrowprops=dict(arrowstyle='->', color='black', lw=1))
# 核心结论
ax.text(-2.5, 4, r'$e^x \ge x + 1$', fontsize=16, color='black',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow'))

# 6. 关键：1:1比例
ax.set_aspect('equal', adjustable='box')

# 7. 坐标轴范围与刻度（适配显式坐标轴）
ax.set_xlim(-3, 3)
ax.set_ylim(-1, 7)
# 设置刻度（对齐坐标轴）
ax.set_xticks(np.arange(-3, 4, 1))
ax.set_yticks(np.arange(-1, 8, 1))
# 刻度标签位置优化
ax.xaxis.set_ticks_position('bottom')  # x刻度在x轴（y=0）上
ax.yaxis.set_ticks_position('left')    # y刻度在y轴（x=0）上

# 8. 隐藏默认的上/右边框（只保留手动绘制的x/y轴）
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)

# 9. 标注坐标轴名称
ax.text(3.1, 0, 'x', fontsize=14, ha='center')  # x轴标签
ax.text(0, 7.2, 'y', fontsize=14, va='center')  # y轴标签

# 10. 其他配置
ax.legend(loc='upper left', fontsize=12)
ax.grid(alpha=0.2, linestyle='-', zorder=0)  # 网格层级最低
ax.set_title(r'$y=e^x$ 与 $y=x+1$（带坐标轴 | 1:1比例）', fontsize=16, pad=20)

plt.tight_layout()
plt.show()