import streamlit as st
import math

# 初始化会话状态（保存节拍值）
if "production_beat" not in st.session_state:
    st.session_state.production_beat = 0.0

# 页面标题
st.title("🚛 转运节拍 & AGV 计算器")
st.markdown("---")

# ======================================
# 左侧：节拍计算
# ======================================
st.subheader("🎯 节拍计算")

col1, col2, col3 = st.columns(3)
with col1:
    trans_beat = st.number_input("日需转运量", format="%.2f", value=0.0)
with col2:
    trans_time = st.number_input("工作时间", format="%.2f", value=0.0)
with col3:
    load_cap = st.number_input("AGV装载数量", format="%.2f", value=0.0)

if st.button("✅ 生成节拍", type="primary"):
    try:
        hourly_vol = trans_beat / trans_time
        hourly_times = hourly_vol / load_cap
        st.session_state.production_beat = 60 / hourly_times

        st.success(f"✅ 节拍：**{st.session_state.production_beat:.2f} 分/次**")

    except:
        st.error("❌ 请输入有效数字！")

st.markdown("---")

# ======================================
# 右侧：AGV 数量计算
# ======================================
st.subheader("🚛 AGV 数量计算")

col_a, col_b = st.columns(2)
with col_a:
    mileage = st.number_input("往返里程（m）", format="%.2f", value=0.0)
    curve = st.number_input("弯道数量", format="%.2f", value=0.0)
with col_b:
    t3 = st.number_input("上料时间", format="%.2f", value=0.0)
    t4 = st.number_input("下料时间", format="%.2f", value=0.0)

if st.button("🧮 计算 AGV 数量", type="primary"):
    try:
        if st.session_state.production_beat <= 0:
            st.warning("⚠️ 请先生成左侧节拍！")
        else:
            T1 = mileage / 125
            T2 = curve * 1
            T5 = (T1 + T2) / 3 + 2
            T6 = T1 + T2 + t3 + t4 + T5

            agv_float = T6 / st.session_state.production_beat
            agv_int = math.ceil(agv_float)

            # 显示结果
            st.markdown("### 📊 计算结果")
            st.success(f"AGV 小数：**{agv_float:.2f}**")
            st.success(f"AGV 取整：**{agv_int} 台**")

    except:
        st.error("❌ 请输入有效数字！")

st.caption("✅ 手机 / 电脑 / 平板 通用浏览器打开即可使用")