# Bài tập Composition và Inheritance

Repository tập hợp các ví dụ Python về hai cách tổ chức và tái sử dụng mã
nguồn: **composition** (kết hợp đối tượng) và **inheritance** (kế thừa).

## Cấu trúc

```text
.
├── part2/   # Ba ví dụ thực tế: nạp dữ liệu, tải dữ liệu và giỏ hàng
└── part4/   # Các ví dụ bổ sung cho phần phản biện
```

- [`part2/README.md`](./part2/README.md) mô tả các bài tập, dữ liệu nguồn,
  dữ liệu trung gian và kết quả đầu ra.
- [`part4/README.md`](./part4/README.md) mô tả từng ví dụ phản biện trong phần 4

## Yêu cầu

- Python 3.13 trở lên.
- [uv](https://docs.astral.sh/uv/) để quản lý môi trường và các thư viện dự án.

Cài đặt môi trường và thư viện từ thư mục gốc:

```powershell
uv sync
```

## Chạy các ví dụ trong part2

```powershell
uv run ex1
uv run ex2
uv run ex3
```

Nên chạy `ex1` trước `ex2`: bài 1 tạo các tệp CSV trong `part2/stage/`, sau đó
bài 2 đọc các tệp này và ghi kết quả vào `part2/target/`. Bài 1 lấy dữ liệu từ
GraphQL nên cần kết nối mạng. Bài 3 độc lập với hai bài còn lại.

## Chạy các ví dụ trong part4

Chạy từng tệp độc lập từ thư mục gốc:

```powershell
uv run python .\part4\tax.py
uv run python .\part4\notification.py
uv run python .\part4\widget.py
uv run python .\part4\milktea.py
```
