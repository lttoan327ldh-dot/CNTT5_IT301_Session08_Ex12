# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | 3 chuỗi `str` (mã bài, tên bài, ca sĩ) | `str`: `"Đã thêm: MÃ - TÊN - CA_SĨ"`, ví dụ `Đã thêm: ZM001 - Bình minh trên phố - Hoàng Lan` | Bẫy 1: `" zm002 "`, `" Mưa đêm "`, `" hoàng lan "` → `Đã thêm: ZM002 - Mưa đêm - Hoàng Lan` (strip, mã `upper()`, ca sĩ `title()`). Bẫy 3/4: thêm vào danh sách vừa bị rút ngắn hoặc rỗng vẫn đúng vì `tail` / `head` đã được cập nhật |
| `count_by_artist(artist)` | 1 chuỗi `str` (tên ca sĩ, có thể sai hoa/thường, thừa khoảng trắng) | `int`: số bài của ca sĩ, ví dụ `Hoàng Lan` → `3` | Bẫy 1: `" HOÀNG LAN "` → vẫn `3`. Ca sĩ không có bài hoặc danh sách trống → `0` |
| `remove_by_artist(artist)` | 1 chuỗi `str` | `str`: `"Đã bỏ 3 bài của Hoàng Lan."` (tên đã chuẩn hóa) | Bẫy 2: bài liền nhau ở đầu → `head` thành ZM003, không sót bài nào. Bẫy 3: bài ở cuối → `tail` lùi về ZM004. Bẫy 4: bỏ hết → `"Đã bỏ 2 bài của Hoàng Lan."`, `head = tail = None`, `size = 0`, không lỗi. Bẫy 5: không có bài (kể cả danh sách trống) → `"Không có bài nào của Lê Vy."`, danh sách giữ nguyên |
| `to_lines()` | Không có | `list[str]` các dòng đánh số từ 1: `"1. ZM003 - Đường về nhà - Minh Khôi"`, ... | Danh sách trống (kể cả sau bẫy 4) → `["Danh sách phát đang trống."]` |

## 2. Giải pháp cho remove_by_artist

- **Node cần giữ khi duyệt:** hai con trỏ. `current` là node đang xét; `previous` là node cuối cùng của phần **đã được giữ lại**. Muốn gỡ `current` phải sửa `previous.next`, vì danh sách đơn không có con trỏ lùi.
- **Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao?** `previous` **không** được bước tiếp. Sau khi gỡ, node đứng sau `current` đã trở thành `previous.next` nhưng chưa được kiểm tra; nếu `previous` bước tiếp thì sẽ trỏ vào node chưa kiểm tra và có thể bỏ sót bài của cùng ca sĩ nằm liền nhau (lỗi ở bẫy 2). Chỉ `current` đi tiếp. `previous` chỉ tiến lên khi node `current` được **giữ**.
- **Cách xử lý các bài ở đầu danh sách:** dùng một node giả `dummy` đặt trước `head` (`dummy.next = head`), cho `previous` bắt đầu từ `dummy`. Khi đó gỡ bài đầu cũng chỉ là `previous.next = current.next`, giống mọi bài khác, không cần `if` riêng. Cuối cùng `head = dummy.next`.
- **Nơi xác định lại `tail`:** sau khi duyệt xong, `previous` chính là bài cuối cùng còn lại. Đặt `tail = previous`; nếu `previous` vẫn là `dummy` (bị gỡ hết) thì `tail = None`. `tail.next` đã là `None` vì lần gỡ/giữ cuối cùng làm `previous.next` bằng `None`. `size` giảm đúng bằng số node đã gỡ.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

Ký hiệu: D = node giả; số `k` là bài `ZM00k`. Ban đầu: `D -> 1 -> 2 -> 3 -> 4 -> 5 -> 6`, `previous = D`.

| Bước | Con trỏ duyệt đang ở (`previous`, `current`) | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | `previous` = D, `current` = ZM001 | ZM001 - Hoàng Lan | Gỡ (`D.next = ZM002`), `previous` đứng yên | `2 -> 3 -> 4 -> 5 -> 6` |
| 2 | `previous` = D, `current` = ZM002 | ZM002 - Hoàng Lan | Gỡ (`D.next = ZM003`), `previous` đứng yên | `3 -> 4 -> 5 -> 6` |
| 3 | `previous` = D, `current` = ZM003 | ZM003 - Minh Khôi | Giữ, `previous` = ZM003 | `3 -> 4 -> 5 -> 6` |
| 4 | `previous` = ZM003, `current` = ZM004 | ZM004 - Hoàng Lan | Gỡ (`ZM003.next = ZM005`), `previous` đứng yên | `3 -> 5 -> 6` |
| 5 | `previous` = ZM003, `current` = ZM005 | ZM005 - Thu An | Giữ, `previous` = ZM005 | `3 -> 5 -> 6` |
| 6 | `previous` = ZM005, `current` = ZM006 | ZM006 - Thu An | Giữ, `previous` = ZM006 | `3 -> 5 -> 6` |
| Kết thúc | `current` = None | | `head = D.next = ZM003`, `tail = previous = ZM006`, `size = 6 - 3 = 3` | `3 -> 5 -> 6` |

## 4. Mã giả của remove_by_artist

```
remove_by_artist(artist):
    artist = strip(artist).title()
    dummy = Node(None); dummy.next = head
    previous = dummy
    current = head
    removed = 0
    while current != None:
        if ca_si_cua(current) == artist:
            previous.next = current.next     # gỡ current
            removed += 1                     # previous đứng yên
        else:
            previous = current               # giữ current
        current = current.next
    if removed == 0:
        return "Không có bài nào của " + artist + "."
    head = dummy.next
    tail = previous nếu previous != dummy, ngược lại None
    size = size - removed
    return "Đã bỏ " + removed + " bài của " + artist + "."
```

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) | Có `tail`, nối thẳng vào sau `tail`, không duyệt |
| `count_by_artist` | O(n) | Duyệt mỗi node đúng một lần |
| `remove_by_artist` | O(n) | Một lần duyệt duy nhất; mỗi node được xét một lần, gỡ node chỉ là sửa một liên kết O(1) |
| `to_lines` | O(n) | Duyệt mỗi node một lần để tạo từng dòng |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn **O(n²)** trong trường hợp xấu nhất (ví dụ k = O(n) bài của ca sĩ nằm khắp danh sách), vì mỗi lần tìm và bỏ một bài phải duyệt lại từ đầu, tốn O(n), lặp k lần được O(n·k). Một lần duyệt như `remove_by_artist` chỉ tốn O(n).
