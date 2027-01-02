# Hoạt hình 2D Việt

Bộ dựng clip dọc hoạt hình 2D bằng mã: chợ nổi, dãy nhà trọ, tiệm tạp hóa, hẻm Sài Gòn, sân quê. Có giọng đọc tiếng Việt, phụ đề chạy theo tiếng và hiệu ứng âm thanh. Không cần After Effects, CapCut hay dịch vụ trả tiền. Dùng được như một skill cho Claude, hoặc tự chạy bằng dòng lệnh.

![Clip mẫu](anh/mau.jpg)

## Học miễn phí

Chưa biết bắt đầu từ đâu? Vào khóa **[Dựng clip 2D, 3D cùng Claude](https://dungclip.isavietnam.app)**: 15 bài tiếng Việt, học từ con số 0, thi đạt có chứng nhận của Viện ISA.

- Chỉ có điện thoại: [ráp clip có giọng, có phụ đề ngay trên web](https://dungclip.isavietnam.app/phong-thu#rap), không cần cài gì.
- Cài bộ này từng bước: [bài 7](https://dungclip.isavietnam.app/bai/bo-cong-cu-2d).

## Dùng với Claude Code

```bash
git clone https://github.com/lvhoang90/hoat-hinh-2d-viet ~/.claude/skills/hoat-hinh-2d-viet
```

Rồi nói, ví dụ: "Dùng skill hoat-hinh-2d-viet làm clip 45 giây kể chuyện anh Hai đi chợ nổi quên đem bóp."

## Clip không có giọng đọc?

Giọng đọc không nằm sẵn trong skill, phải cài VieNeu-TTS một lần. Dán câu này vào Claude Code:

> Dùng skill hoat-hinh-2d-viet, chạy `lam_clip.py --kiem` để xem máy tôi thiếu gì. Đưa lệnh cài cho tôi duyệt. Cài xong thì chạy `lam_clip.py` để làm clip có giọng đọc thật.

Nghe tiếng xè xè thay vì lời đọc nghĩa là clip đang dùng giọng giả, chỉ để xem hình. Bản mới không cho xuất mp4 bằng giọng giả nữa. Ai tải skill trước ngày 02/01/2027 thì nhờ Claude cập nhật (`git pull` trong thư mục skill).

Khung chat Claude trên web hoặc điện thoại không hợp để chạy bộ đọc này. Chỉ có điện thoại thì [tự thu giọng và ráp ngay trên web](https://dungclip.isavietnam.app/phong-thu#rap).

## Giọng v4, khỏi cài bộ đọc

Máy khó cài VieNeu-TTS thì dùng giọng v4. Giọng này chạy trên máy chủ của VieNeu, không cần tài khoản. Chỉ cần ghi tên giọng vào dòng `giong` của tệp tin, hoặc của riêng một cảnh. Số sau `@` là tốc độ đọc.

| Ghi ở dòng `giong` | Hợp với |
|---|---|
| `v4:my-duyen@1.5` | Nữ, dẫn chuyện nhịp nhanh |
| `v4:mai-be-phuong@1.2` | Nữ miền Nam, vui nhộn |
| `v4:dang-quan@1.2` | Nam miền Nam, nói chuyện đồ công nghệ |
| `v4:adam-2@1.15` | Nam giọng Bắc, đọc tin nghiêm túc |

Giọng Mỹ Duyên v4 khá hiền, nên máy tự nâng cao độ ở câu hỏi và câu cảm thán. Muốn đổi thì thêm `"nhan"` vào tệp tin hoặc một cảnh: `0` tắt, `1` vừa, `1.4` nhiều. Giọng khác cũng dùng được.

Xem thêm giọng ở [trang VieNeu](https://www.vieneu.io/giong-doc). Câu nhờ Claude:

> Dùng skill hoat-hinh-2d-viet, đổi clip này sang giọng `v4:my-duyen@1.5`, cho nhân vật nam nói giọng `v4:dang-quan@1.2`, rồi dựng lại.

Cần biết trước khi dùng:

- **Lời đọc được gửi lên máy chủ VieNeu.** Nội dung riêng tư thì dùng giọng v3 cài trên máy.
- Miễn phí khoảng 3.000 ký tự và 20 lần gọi mỗi ngày, tính theo mạng đang dùng (số liệu ngày 02/01/2027, họ có thể đổi). Máy tự đếm và dừng khi gần hết.
- Vẫn cần ffmpeg, Node và môi trường `.dung` để dựng hình, khớp phụ đề.

## Cài đặt

Cần `ffmpeg`, Node 18 trở lên, Python 3.12. Bản này đã chạy thử trên Linux; Windows và macOS chưa thử.

```bash
npm install
npx playwright install chromium
```

Giọng đọc và máy nghe lại nên để hai môi trường riêng:

```bash
python3.12 -m venv .giong && .giong/bin/pip install "vieneu>=3.9.1" soundfile numpy "numba>=0.61" "llvmlite>=0.44" praat-parselmouth
python3.12 -m venv .dung && .dung/bin/pip install faster-whisper soundfile numpy praat-parselmouth
```

`doc_giong.py` và `tao_mau_giong.py` chạy bằng `.giong/bin/python`, các tệp còn lại bằng `.dung/bin/python`. Trên Windows, đường dẫn là `.giong\Scripts\python.exe`, `.dung\Scripts\python.exe`, và nên đặt `PYTHONUTF8=1` khi chạy lẻ từng lệnh. Lần đầu máy tự tải mô hình giọng và mô hình nghe, khá nặng.

## Chạy thử clip mẫu

Coi hình liền, chưa cần giọng:

```bash
cd xuong
../.dung/bin/python giong_gia.py ../tin/mau_cho-noi.json /tmp/thu
../.dung/bin/python dung.py ../tin/mau_cho-noi.json /tmp/thu --anh 1,5,9
```

Làm trọn clip có giọng đọc thật, một lệnh:

```bash
cd xuong
python3 lam_clip.py ../tin/mau_cho-noi.json /tmp/clip --luot 5
```

Hoặc chạy lẻ từng bước:

```bash
cd xuong
../.giong/bin/python doc_giong.py ../tin/mau_cho-noi.json /tmp/clip --luot 5
../.dung/bin/python chon_luot.py ../tin/mau_cho-noi.json /tmp/clip --cham 0/1
../.dung/bin/python chon_luot.py ../tin/mau_cho-noi.json /tmp/clip
../.dung/bin/python dung.py ../tin/mau_cho-noi.json /tmp/clip
```

Clip nằm ở `/tmp/clip/mau_cho-noi.mp4`.

## Đổi thành kênh của bạn

- `xuong/kenh.js`: tên kênh, ID, ảnh đại diện.
- `xuong/thuong_hieu.css`: màu và phông.
- `xuong/2d/dien_vien.js`: thêm nhân vật riêng.
- Giọng: ghi tên một giọng có sẵn của VieNeu-TTS vào dòng `giong`, dùng giọng v4 ở mục trên, hoặc tạo mẫu nói nhanh bằng `tao_mau_giong.py`.

Cách viết kịch bản, tọa độ, vùng an toàn: xem `SKILL.md`.

## Giấy phép

Tác giả: **Lương Việt Hoàng** (kênh TikTok [@tinnoihong](https://www.tiktok.com/@tinnoihong)).

Mã và hình vẽ: MIT, dùng thương mại thoải mái, giữ lại tệp `LICENSE`. Phông: SIL OFL 1.1. Âm thanh: CC0. Chi tiết ở `GHI-CONG.md`.

Đừng dùng bộ này để làm tin giả hoặc nhái giọng người chưa đồng ý. Khi đăng nhớ bật nhãn nội dung AI.

---

**English:** Code-only 2D cartoon toolkit for vertical videos with Vietnamese scenery, Vietnamese TTS, word-timed captions and CC0 sound effects. Works as a Claude skill or from the command line. MIT licensed. Free course (in Vietnamese): https://dungclip.isavietnam.app
