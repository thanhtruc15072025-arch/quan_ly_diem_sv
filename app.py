
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUẢN LÍ ĐIỂM SINH VIÊN", layout="wide")
st.title("QUẢN LÍ ĐIỂM SINH VIÊN")

df = pd.DataFrame({
    "Họ tên": ["Loan", "Diễm", "Anh", "Minh", "Dũng", "Anh", "Thư", "Thơ", "Như", "Hoàng"],
    "Chuyên cần": [8.0, 8.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 9.5],
    "Giữa kì": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.0],
    "Cuối kì": [8.0, 8.5, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5],
})

# Tính điểm tổng kết
df["Tổng kết"] = (
    df["Chuyên cần"] * 0.2
    + df["Giữa kì"] * 0.3
    + df["Cuối kì"] * 0.5
).round(2)

# Xếp loại sinh viên
def xep_loai(d):
    if d >= 8.5:
        return "Giỏi"
    if d >= 7.0:
        return "Khá"
    if d >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Hiển thị bảng điểm
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê điểm
tb = df["Tổng kết"].mean()
max_sv = df.loc[df["Tổng kết"].idxmax()]
min_sv = df.loc[df["Tổng kết"].idxmin()]
dat = (df["Tổng kết"] >= 5.0).sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Điểm TB Lớp", f"{tb:.2f}")
c2.metric("Cao nhất", f"{max_sv['Tổng kết']:.2f}", max_sv["Họ tên"])
c3.metric("Thấp nhất", f"{min_sv['Tổng kết']:.2f}", min_sv["Họ tên"])
c4.metric("Số SV đạt", f"{dat}/{len(df)}")

# Chọn sinh viên
ten = st.selectbox("Chọn sinh viên", df["Họ tên"])
sv = df[df["Họ tên"] == ten].iloc[0]

st.write(
    f"Chuyên cần: {sv['Chuyên cần']} | Giữa kì: {sv['Giữa kì']} | "
    f"Cuối kì: {sv['Cuối kì']} | Tổng kết: {sv['Tổng kết']} | "
    f"Xếp loại: {sv['Xếp loại']}"
)

# Vẽ biểu đồ
fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.barh(df["Họ tên"], df["Tổng kết"])

ax.set_title("Điểm tổng kết 10 sinh viên")
ax.set_xlabel("Điểm")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10.5)
ax.invert_yaxis()

for b in bars:
    W = b.get_width()
    ax.text(
        W + 0.15,
        b.get_y() + b.get_height()/2,
        f"{W:.2f}",
        va="center"
    )

st.pyplot(fig)

st.caption("Họ và tên: Nguyễn Thị Thanh Trúc - MSSV: 082308002069")
    




