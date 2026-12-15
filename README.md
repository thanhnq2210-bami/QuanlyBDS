# Land Investment Intelligence – V1.0 scaffold

Ứng dụng phân tích giá đất cá nhân, chạy cục bộ trên Windows.

## Phạm vi dữ liệu
- Chỉ `Đất ở` và `Đất trồng cây`.
- Đất trồng cây chia `Đất trồng cây lâu năm` và `Đất trồng cây hàng năm`.
- Giá chào bán, giá giao dịch, bảng giá Nhà nước, giá thẩm định và giá khảo sát được lưu riêng.
- Lịch sử bắt đầu từ thời điểm triển khai; không tự tạo dữ liệu quá khứ.

## Cài đặt trên Windows
1. Cài Python 3.11 hoặc mới hơn.
2. Giải nén dự án vào thư mục dễ nhớ, ví dụ `C:\LandInvestment`.
3. Mở Command Prompt tại thư mục dự án.
4. Chạy:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Trình duyệt sẽ mở ứng dụng tại địa chỉ localhost do Streamlit hiển thị.

## Nhập Excel
Mở `templates/land_price_template.xlsx`, điền dữ liệu, sau đó vào mục Quản lý dữ liệu > Nhập Excel.

Các cột bắt buộc:
`Tinh_thanh`, `Phuong_xa`, `Tuyen_duong`, `Loai_dat`, `Nhom_dat`,
`Loai_gia`, `Gia_m2_VND`, `Ngay_ghi_nhan`.

**Lưu ý:** Trong scaffold này, bước kiểm tra file Excel đã có; chức năng ghi hàng loạt vào database là phần cần hoàn thiện tiếp theo. Không có dữ liệu mẫu giả lập được ghi vào cơ sở dữ liệu.

## Sao lưu
Đóng ứng dụng và sao chép `data/land_price.db` sang ổ đĩa hoặc thư mục backup riêng. Không đưa database cá nhân lên GitHub.

## GitHub Private
Tạo repository Private. Không commit file `.db`, thông tin đăng nhập, API key hoặc dữ liệu tin rao có giới hạn sử dụng.

## Collector
Thư mục `collectors/` cung cấp giao diện adapter. Chưa tích hợp sẵn website cụ thể. Trước khi kết nối một nguồn, cần kiểm tra điều khoản, quyền truy cập, giới hạn API và quyền lưu trữ/tái sử dụng dữ liệu.

## Trạng thái V1.0 scaffold
Đã có: cấu trúc DB, nhập trực tiếp, kiểm tra cấu trúc Excel, dashboard, phân tích dữ liệu đã lưu, watchlist, khai báo nguồn, tính toán kịch bản đầu tư.
Cần hoàn thiện tiếp: ghi hàng loạt từ Excel, bộ lọc địa giới chuẩn toàn quốc, bản đồ tương tác, collector thực tế, kiểm thử và đóng gói cài đặt.
