# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                            | Thông báo trong các bẫy                                       |
| --------- | ------------------- | --------------------------------------------------- | ------------------------------------------------------------- |
| 1         | không cần           | Danh sách sách, tổng đầu sách, số cuốn, trị giá kho | không có sách                                                 |
| 2         | string,int          | Cộng tồn sách cũ hoặc thêm sách mới                 | Mã trống, mã trùng, tên trống, giá hoặc số lượng không hợp lệ |
| 3         | string, int         | Trừ tồn, in số cuốn còn lại                         | Mã không có, số lượng sai, bán quá tồn                        |
| 4         | không cần           | in tối đa 3 sách có tồn nhiều nhất                  | Kho rỗng                                                      |
| Menu      | string              | Thực hiện chức năng tương ứng                       | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.           |

## 2. Luồng chương trình
Hiển thị menu gồm 5 chức năng.
Nhận lựa chọn từ người dùng.
Kiểm tra lựa chọn:
1: Hiển thị kho và tổng giá trị tồn kho.
2: Nhập mã sách, kiểm tra sách đã tồn tại hay chưa. Nếu có thì cộng dồn, nếu chưa thì nhập thông tin và thêm mới.
3: Nhập mã và số lượng bán, kiểm tra mã và số tồn trước khi trừ.
4: Hiển thị 3 sách có số lượng tồn lớn nhất.
5: In thông báo thoát và kết thúc chương trình.
Nếu lựa chọn không hợp lệ, in thông báo lỗi và yêu cầu nhập lại.
Lặp lại menu cho đến khi người dùng chọn 5
## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
Sử dụng sorted() để tạo danh sách mới, sắp xếp theo số lượng tồn giảm dần. Khi số lượng bằng nhau, giữ thứ tự ban đầu bằng tính ổn định của sorted().
Danh sách kho ban đầu không bị thay đổi.
Bộ nhớ phụ: O(n) vì tạo một danh sách mới chứa tối đa n đầu sách.
## 4. Big-O

| Chức năng   | Big-O thời gian | Lý do                                                                          |
| ----------- | --------------- | ------------------------------------------------------------------------------ |
| 1. Xem kho  | O(n)            | Duyệt toàn bộ danh sách để in sách và tính tổng.                               |
| Nhập sách   | O(n)            | Tìm mã sách bằng cách duyệt danh sách; thêm cuối danh sách là O(1) trung bình. |
| 3. Bán sách | O(n)            | Tìm mã sách bằng cách duyệt danh sách                                          |
| 4. Top 3    | O(nlogn)        | Sắp xếp danh sách sách theo số lượng tồn.                                      |
| Menu        | O(1)            | Kiểm tra lựa chọn và gọi chức năng tương ứng.                                  |