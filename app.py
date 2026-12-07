import streamlit as st
import pandas as pd

st.title("📊 تطبيق تحليل الربحية (Profitability Analysis)")

# إدخال البيانات المالية
revenue = st.number_input("إجمالي الإيرادات (Revenue)", min_value=0.0, value=10000.0)
fixed_costs = st.number_input("التكاليف الثابتة (Fixed Costs)", min_value=0.0, value=3000.0)
variable_costs = st.number_input("التكاليف المتغيرة (Variable Costs)", min_value=0.0, value=4000.0)

# الحسابات الأساسية
total_costs = fixed_costs + variable_costs
net_profit = revenue - total_costs
profit_margin = (net_profit / revenue * 100) if revenue > 0 else 0

# عرض النتائج
st.subheader("النتائج المالية:")
col1, col2, col3 = st.columns(3)
col1.metric("صافي الربح", f"{net_profit:,.2f}")
col2.metric("إجمالي التكاليف", f"{total_costs:,.2f}")
col3.metric("هامش الربح", f"{profit_margin:.2f}%")

# رسم بياني بسيط
data = pd.DataFrame({
    "البند": ["الإيرادات", "التكاليف الكلية", "صافي الربح"],
    "القيمة": [revenue, total_costs, net_profit]
})
st.bar_chart(data.set_index("البند"))
