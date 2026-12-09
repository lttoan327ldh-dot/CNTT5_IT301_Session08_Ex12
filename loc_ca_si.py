"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        artist = self._normalize_artist(artist)
        value = code + " - " + title + " - " + artist

        node = Node(value)
        if self.tail is None:       # danh sách rỗng: node mới vừa là head vừa là tail
            self.head = node
        else:
            self.tail.next = node   # nối vào sau tail hiện tại
        self.tail = node
        self.size += 1
        return "Đã thêm: " + value

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        artist = self._normalize_artist(artist)
        count = 0
        current = self.head
        while current is not None:
            if self._artist_of(current) == artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        artist = self._normalize_artist(artist)

        # Node giả đứng trước head: bài ở đầu danh sách được gỡ giống mọi bài khác
        dummy = Node(None, self.head)
        previous = dummy            # node cuối cùng trong phần ĐÃ GIỮ lại
        current = self.head
        removed = 0

        while current is not None:
            if self._artist_of(current) == artist:
                previous.next = current.next   # gỡ current: previous nối thẳng sang node sau
                removed += 1
                # KHÔNG dời previous: node sau current chưa được kiểm tra
            else:
                previous = current             # giữ current: previous tiến lên
            current = current.next

        if removed == 0:
            return "Không có bài nào của " + artist + "."

        self.head = dummy.next
        self.tail = previous if previous is not dummy else None  # previous = bài cuối còn lại
        self.size -= removed
        return "Đã bỏ " + str(removed) + " bài của " + artist + "."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        position = 1
        current = self.head
        while current is not None:
            lines.append(str(position) + ". " + current.value)
            position += 1
            current = current.next
        return lines

    # ----- phương thức phụ -----
    @staticmethod
    def _normalize_artist(artist):
        """Bỏ khoảng trắng hai đầu, viết hoa chữ cái đầu mỗi từ."""
        return artist.strip().title()

    @staticmethod
    def _artist_of(node):
        """Tên ca sĩ là phần cuối của chuỗi "MÃ - TÊN - CA_SĨ"."""
        return node.value.rsplit(" - ", 1)[-1]


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
