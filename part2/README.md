# Part 2: Ví dụ thực tế

Thư mục `part2` gồm 3 ví dụ về composition và inheritance, cùng dữ liệu đầu
vào, dữ liệu trung gian, kết quả đầu ra và tiện ích dùng chung cho cả 3 ví dụ 

## Kiến trúc tổng thể
![Workflow](docs/architect.drawio.png)

Kiến trúc luồng dữ liệu cho ví dụ 1,2
## Cấu trúc thư mục

```text
part2/
├── ex1_ingestion/   # Ví dụ 1: Hệ thống Trích xuất Dữ liệu Đa nguồn
├── ex2_load_data/   # Ví dụ 2: Hệ thống Ghi Dữ liệu vào Đích Lưu trữ
├── ex3_shopping/    # Ví dụ 3: Hệ thống Giỏ hàng và Theo dõi Số lượng Sản phẩm
├── docs/            # Các sơ đồ thiết kế trong các ví dụ
├── source/          # Dữ liệu nguồn 
├── stage/           # Các tệp CSV trung gian của (kết quả của ví dụ 1)
├── target/          # Dữ liệu đầu ra delta, parquet (kết quả của ví dụ 2)
└── utility/         # Tiện ích dùng chung
```

## Chức năng các ví dụ

- **`ex1_ingestion` — nạp dữ liệu:** triển khai quy trình đọc dữ liệu theo hai
  cách: inheritance và composition. Dữ liệu được đọc từ `source/question.json`,
  `source/question.db` và truy vấn GraphQL; các kết quả được ghi thành CSV trong
  `stage/`.
- **`ex2_load_data` — tải dữ liệu:** đọc ba tệp CSV trong `stage/`, ghép dữ liệu
  rồi minh họa cách ghi theo inheritance và composition. Kết quả được lưu trong
  `target/delta/` và `target/parquet/`.
- **`ex3_shopping` — giỏ hàng:** so sánh cách triển khai giỏ hàng và chức năng
  đếm số sản phẩm bằng inheritance với composition.

## Dữ liệu và tiện ích

- `source/` chứa dữ liệu JSON, SQLiteDB và câu truy vấn GraphQL được bài 1 sử dụng.
- `stage/` chứa các tệp CSV trung gian (`json_data.csv`, `db_data.csv`,
  `graphql_data.csv`) do bài 1 tạo và bài 2 đọc.
- `target/` chứa các kết quả Delta Lake và Parquet do bài 2 tạo.
- `utility/` cung cấp logger được các bài tập dùng để in thông tin thực thi.

## Hướng dẫn cách chạy

Chạy lệnh từ thư mục gốc của repository: 

```powershell
uv run ex1 
uv run ex2 
uv run ex3
```
Nên chạy ex1 trước ex2: bài 1 tạo các tệp CSV trong part2/stage/, sau đó bài 2 đọc các tệp này và ghi kết quả vào part2/target/. Bài 1 lấy dữ liệu từ GraphQL nên cần kết nối mạng. Bài 3 độc lập với hai bài còn lại.