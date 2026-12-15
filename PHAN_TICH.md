# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Nhật Minh
- **Lớp:** HN-K25-CNTT1
- **Link repository:** https://github.com/nhatminhhangbot/HN-K25-CNTT1_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) i5-6300U CPU @ 2.40GHz, Windows 10, Python 3.14

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng                                | Cấu trúc đã chọn                                                                   | Thao tác chính và Big-O                                                 | Lý do chọn                                                                                                                             | Phương án đã loại và vì sao                                                                                              |
| ---------------------------------------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Hàng xe chờ (FR-01, FR-05)               | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`)                  | `enqueue` $O(1)$, `dequeue` $O(1)$, `size` $O(1)$                       | Đảm bảo nguyên tắc vào trước ra trước (FIFO) và thêm/lấy đầu-cuối trong thời gian hằng số đúng ràng buộc tự cài đặt.                   | `list` dùng `pop(0)` tốn $O(n)$ do phải dịch chuyển phần tử; `collections.deque` vi phạm ràng buộc tự cài đặt bằng Node. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng đợi `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` $O(1)$                                                         | Tách biệt rõ hai mức ưu tiên, chỉ cần kiểm tra rỗng và lấy phần tử đầu hàng trong $O(1)$ kết hợp biến đếm để chống bỏ đói hàng thường. | Gộp chung một danh sách và sắp xếp lại mỗi lần gọi xe sẽ tốn $O(n \log n)$ hoặc $O(n)$.                                  |
| Xe rời hàng chờ (FR-07)                  | Duyệt tuyến tính trên `LinkedQueue` (`roi_hang`)                                   | `roi_hang` $O(n)$                                                       | Tìm node đầu tiên khớp biển số và cập nhật trực tiếp liên kết `head`/`tail` mà không cần cấp phát bộ nhớ phụ.                          | Dùng `dict` hoặc `set` để tra cứu $O(1)$ bị cấm theo ràng buộc thiết kế C-03.                                            |
| Lịch sạc có Hoàn tác, Làm lại (FR-03)    | `list` (`ds_lich`) + hai ngăn xếp `LinkedStack` (`_lich_su`, `_lam_lai`)           | `push`/`pop`/`clear` $O(1)$; thao tác trên `ds_lich` $O(1)$ hoặc $O(n)$ | Cơ chế Hoàn tác/Làm lại luôn thao tác trên biến cố gần nhất (LIFO), khớp tự nhiên với ngăn xếp tự cài đặt.                             | Chỉ dùng một ngăn xếp đơn không thể lưu giữ nhánh thao tác đã hoàn tác để phục vụ chức năng Làm lại.                     |
| Danh sách 5 xe vừa gọi (FR-06)           | `collections.deque(maxlen=5)`                                                      | `append` $O(1)$                                                         | Tự động lưu tối đa 5 xe gần nhất theo thứ tự cũ trước mới sau và tự loại phần tử cũ nhất khi đầy.                                      | Dùng `list` và tự cắt lát/xoá đầu thủ công tốn $O(n)$ và dễ phát sinh lỗi chỉ số.                                        |
| Tính tiền theo bậc (FR-08)               | Danh sách tuple `BANG_GIA` + hàm đệ quy `tien_sac`                                 | $O(k)$ với $k$ là số bậc giá                                            | Phản ánh tự nhiên cấu trúc tính cước luỹ tiến theo từng bậc từ trên xuống dưới cho đến khi hết số kWh.                                 | Dùng vòng lặp `for`/`while` hoặc `sum()` vi phạm yêu cầu bắt buộc sử dụng đệ quy của FR-08.                              |

## 2. Độ phức tạp các phương thức

| Phương thức                     | Big-O (xấu nhất) | Lý do (một câu)                                                                                                                 |
| ------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| LinkedQueue.enqueue             | $O(1)$           | Tạo node mới và gắn trực tiếp vào con trỏ `tail` (hoặc cả `head` và `tail` nếu hàng rỗng) mà không cần duyệt danh sách.         |
| LinkedQueue.dequeue             | $O(1)$           | Lấy giá trị tại `head` và dời `head` sang `head.next` với số phép gán hằng số.                                                  |
| LinkedQueue.roi_hang            | $O(n)$           | Trường hợp xấu nhất phải duyệt tuần tự từ `head` đến node cuối cùng mới tìm thấy phần tử cần xoá.                               |
| LichSac.huy_lich                | $O(n)$           | Phải tìm chỉ số của biển số trong `ds_lich` và dịch chuyển các phần tử phía sau khi `pop(vi_tri)`.                              |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$           | Lấy thao tác từ `_lich_su` mất $O(1)$, nhưng chèn lại biển số vào đúng `vi_tri` cũ trên `ds_lich` tốn $O(n)$ do dịch phần tử.   |
| TramSac.xe_den                  | $O(n)$           | Cần duyệt qua danh sách xe đang chờ ở cả hai hàng để kiểm tra trùng biển số trước khi xếp hàng.                                 |
| TramSac.goi_xe                  | $O(1)$           | Kiểm tra điều kiện ưu tiên, lấy đầu hàng đợi phù hợp, cập nhật biến đếm và thêm vào `gan_day` đều chạy trong thời gian hằng số. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

| `n`   | `list.pop(0)` (ms) | `LinkedQueue` (ms) | `deque` (ms) |
| ----- | ------------------ | ------------------ | ------------ |
| 20000 | 39.6               | 4.7                | 1.2          |
| 40000 | 157.3              | 9.6                | 2.3          |
| 80000 | 734.6              | 22.8               | 6.1          |

**Nhận xét:** Khi `n` gấp đôi (từ `20000` lên `40000` rồi lên `80000`), thời gian của `list.pop(0)` tăng khoảng 4 lần (`39.6 ms -> 157.3 ms -> 734.6 ms`) vì mỗi lần `pop(0)` phải dịch chuyển toàn bộ phần tử còn lại sang trái nên tổng chi phí tăng bậc hai theo `n` (O(n^2)). Ngược lại, thời gian của `LinkedQueue` (`4.7 ms -> 9.6 ms -> 22.8 ms`) và `deque` (`1.2 ms -> 2.3 ms -> 6.1 ms`) chỉ tăng khoảng 2 lần khi `n` gấp đôi do mỗi lần lấy đầu hàng tốn O(1) nên tổng chi phí tuyến tính (O(n)), trong đó `deque` nhanh hơn nhờ cài đặt bằng mã C và tính cục bộ bộ nhớ tốt hơn. Với VoltGo Station, nên dùng cấu trúc hàng đợi có thao tác đầu hàng O(1) (`LinkedQueue` theo ràng buộc tự cài đặt và `collections.deque` khi được phép) để đảm bảo hiệu năng ổn định khi số lượng xe chờ tăng cao.
## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm                | Đúng/Sai với yêu cầu | Big-O    | Giải thích                                                                                                                                                                        |
| ------------------ | -------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ai_tong_kwh`      | Đúng                 | $O(n)$   | Duyệt qua từng phiên một lượt và cộng dồn `phien["kwh"]` (trả về `0` khi rỗng), không làm thay đổi danh sách đầu vào.                                                             |
| `ai_bo_phien_xong` | Sai                  | $O(n^2)$ | Gọi `ds_phien.remove(phien)` khi đang duyệt bằng `for` làm lệch chỉ số (bỏ sót phần tử kế tiếp khi có hai phiên `"xong"` liền nhau) và làm biến đổi trực tiếp list đầu vào.       |
| `ai_dem_luot`      | Đúng (chưa tối ưu)   | $O(n^2)$ | Trả về đúng danh sách `(bien_so, so_luot)` theo thứ tự xuất hiện đầu tiên, nhưng gọi `ds_bien_so.count(bs)` và quét list kết quả bên trong vòng lặp làm độ phức tạp tăng bậc hai. |
