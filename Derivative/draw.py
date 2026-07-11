import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体（避免乱码）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 扩大x范围：0.1到5（覆盖更多区间，体现大小关系）
x = np.linspace(0.1, 5, 1000)  # 1000个点保证曲线平滑
y_ln = np.log(x)                # ln(x)
y_func = 2 * (x - 1) / (x + 1)  # 2(x-1)/(x+1)

# 2. 创建画布
plt.figure(figsize=(10, 6))

# 3. 绘制函数曲线（加粗+醒目颜色）
plt.plot(x, y_ln, color='#1f77b4', linewidth=2.5, label=r'$y = \ln x$')
plt.plot(x, y_func, color='#ff7f0e', linewidth=2.5, label=r'$y = \frac{2(x-1)}{x+1}$')

# 4. 标注关键信息（强化大小关系）
# 标注交点(1,0)
plt.scatter([1], [0], color='black', s=80, zorder=10, edgecolor='white')
plt.annotate('交点 (1, 0)', xy=(1, 0), xytext=(1.2, -0.5), fontsize=12,
             arrowprops=dict(arrowstyle='->', color='black', lw=1))

# 标注不同区间的大小关系
plt.text(0.3, 0.2, r'$\ln x > \frac{2(x-1)}{x+1}$', fontsize=12, color='black')
plt.text(2, 0.5, r'$\ln x < \frac{2(x-1)}{x+1}$', fontsize=12, color='black')

# 辅助线：x轴、y轴、x=1
plt.axhline(y=0, , linestyle='-', alpha=0.5, lw=1)
plt.axvline(x=0, color='gray', linestyle='-', alpha=0.5, lw=1)
plt.axvline(x=1, color='red', linestyle='--', alpha=0.7, lw=1)

# 5. 坐标轴与标题设置
plt.xlabel('x', fontsize=14)
plt.ylabel('y', fontsize=14)
plt.title(r'$\ln x$ 与 $\frac{2(x-1)}{x+1}$ 的大小关系（区间：0.1~5）', fontsize=16)
plt.xlim(0.1, 5)
plt.ylim(-1.5, 2)
plt.xticks([0.1, 1, 2, 3, 4, 5], fontsize=12)
plt.yticks([-1.5, -1, 0, 0.5, 1, 1.5, 2], fontsize=12)

# 6. 网格+图例（提升可读性）
plt.grid(True, alpha=0.3, linestyle='-')
plt.legend(fontsize=14, loc='upper left')

# 7. 显示/保存图像
plt.tight_layout()
plt.show()