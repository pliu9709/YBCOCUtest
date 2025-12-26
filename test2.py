import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 设置网页标题
st.set_page_config(page_title="YBCO 热分析演示")
st.title("超导带材漏热交互分析仪")

# 2. 在侧边栏设置输入
st.sidebar.header("实验参数设置")
current = st.sidebar.number_input("运行电流 (A)", value=240)
temp_high = st.sidebar.slider("热端温度 (K)", 20, 100, 50)
temp_low = st.sidebar.slider("冷端温度 (K)", 4, 20, 7)

# 3. 主界面展示逻辑
st.write(f"### 当前模拟配置：电流 {current}A，温区 {temp_low}K - {temp_high}K")

# 模拟一个简单的绘图（这里可以换成你之前的复杂计算逻辑）
x = np.linspace(0, 10, 100)
y = np.sin(x) * current / 100

fig, ax = plt.subplots()
ax.plot(x, y, label="模拟漏热曲线")
ax.set_xlabel("长度 (mm)")
ax.set_ylabel("热功率 (W)")
ax.legend()

# 4. 在网页上显示图表
st.pyplot(fig)

# 5. 显示数据表
st.write("局部热流数据摘要：", {"Max Q": np.max(y), "Min Q": np.min(y)})