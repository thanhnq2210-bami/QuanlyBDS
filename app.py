import streamlit as st
from services.db import init_db

st.set_page_config(page_title="Land Investment Intelligence", page_icon="🌱", layout="wide")
init_db()

st.title("🌱 Land Investment Intelligence")
st.caption("Hệ thống theo dõi, phân tích và hỗ trợ quyết định đầu tư đất cá nhân")

st.info(
    "Phiên bản khung V1.0. Dữ liệu chỉ bắt đầu được ghi nhận từ khi anh triển khai hệ thống. "
    "Các số liệu mẫu không được tạo tự động; hãy nhập dữ liệu thật qua Excel hoặc biểu mẫu."
)

from services.db import get_connection
with get_connection() as conn:
    total = conn.execute("SELECT COUNT(*) FROM price_observations").fetchone()[0]
    streets = conn.execute("SELECT COUNT(DISTINCT street_id) FROM price_observations").fetchone()[0]
    sources = conn.execute("SELECT COUNT(*) FROM data_sources").fetchone()[0]
    watch = conn.execute("SELECT COUNT(*) FROM watchlist").fetchone()[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Bản ghi giá", f"{total:,}")
c2.metric("Tuyến đường có dữ liệu", f"{streets:,}")
c3.metric("Nguồn dữ liệu", f"{sources:,}")
c4.metric("Khu vực quan tâm", f"{watch:,}")

st.subheader("Bắt đầu sử dụng")
st.markdown("""
1. Vào **Quản lý dữ liệu** để nhập Excel hoặc thêm bản ghi.
2. Vào **Phân tích giá** để lọc và xem biểu đồ.
3. Vào **Khu vực quan tâm** để theo dõi các tuyến đường cần chú ý.
4. Vào **Nguồn dữ liệu** để quản lý nguồn và trạng thái kết nối.
""")
st.warning("Giá chào bán, giá giao dịch, bảng giá Nhà nước và giá thẩm định được lưu thành các loại riêng; không gộp thành một chỉ tiêu.")
