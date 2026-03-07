# Anti Doxxing bằng Python

Script `anti_doxxing.py` dùng regex để che thông tin nhạy cảm phổ biến:

- Email
- Số điện thoại
- IPv4
- Chuỗi giống số thẻ
- Chuỗi giống mã định danh 9-14 chữ số

## Chạy nhanh

```bash
python anti_doxxing.py "Liên hệ tôi: me@example.com, +84 912 345 678, IP 192.168.1.10"
```

Hoặc đọc từ file:

```bash
python anti_doxxing.py --file input.txt
```

> Lưu ý: Regex chỉ là lớp lọc cơ bản, có thể cần tuỳ chỉnh theo ngôn ngữ/định dạng dữ liệu thực tế.
