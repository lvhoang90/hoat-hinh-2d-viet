---
name: hoat-hinh-2d-viet
description: Dựng clip dọc 9:16 hoạt hình 2D kể chuyện đậm chất Việt (chợ nổi, nhà trọ, tạp hóa, hẻm Sài Gòn, sân quê) hoàn toàn bằng mã, có giọng đọc tiếng Việt, phụ đề chạy theo tiếng, hiệu ứng âm thanh và thẻ theo dõi. Dùng khi người dùng muốn làm clip TikTok, Reels, Shorts hoạt hình, clip tin tức vui, clip kể chuyện có nhân vật, hoặc thêm nhân vật và bối cảnh mới cho bộ vẽ này.
---

# Hoạt hình 2D Việt

Mỗi clip gồm hai tệp cùng tên trong `tin/`: `<ma>.json` (lời, chữ, âm thanh, nguồn) và `<ma>.js` (diễn xuất). Mọi hình là mã vẽ canvas, không dùng ảnh ngoài. Xem trước cặp `tin/mau_cho-noi.json` và `.js`, đó là mẫu chuẩn.

Cách cài ở `README.md`. Tên kênh, ID, ảnh đại diện sửa ở `xuong/kenh.js`; màu ở đầu `xuong/thuong_hieu.css`.

## Trước hết: máy có đọc được giọng chưa

Giọng đọc **không nằm sẵn** trong skill, phải cài VieNeu-TTS một lần. Trước khi làm clip đầu tiên trên một máy, chạy trong `xuong/`:

```bash
python lam_clip.py --kiem
```

(Dùng `python3` hoặc `py` tùy máy.) Còn dòng `THIẾU` thì cho người dùng xem danh sách và lệnh cài, họ đồng ý thì cài rồi kiểm lại.

- **Không giao clip thiếu lời đọc mà không nói.** Giọng giả chỉ là tiếng xè giữ chỗ để chụp khung hình, không phải giọng đọc.
- Máy không cài được (khung chat web, không tải được mô hình): nói thẳng là chưa làm được giọng ở đây. Các lối ra: dùng giọng v4 (dưới đây), làm trên Claude Code ở máy tính, hoặc tự thu giọng rồi ráp ở https://dungclip.isavietnam.app/phong-thu#rap.
- **Giọng v4** (`"giong": "v4:my-duyen@1.5"`, thêm ở `README.md`): không cần cài bộ đọc, nhưng lời đọc được gửi lên máy chủ VieNeu. Nói rõ điều này và chờ người dùng đồng ý mới đổi. Hết phần miễn phí trong ngày thì dừng, không gọi cố.
- Không tự thay bằng dịch vụ giọng khác, nhất là dịch vụ trả tiền, khi người dùng chưa đồng ý.

## Trình tự

Chạy trong thư mục `xuong/`. `T` là `../tin/<ma>.json`, `D` là một thư mục dựng bất kỳ ngoài kho.

1. **Viết lời** vào JSON, viết diễn xuất vào JS. Số hàm trong `KICH.canh` bằng số cảnh `vui` (cảnh `ket` không cần hàm).
2. **Soát mốc**: `python soat_moc.py T`, phải ra `Mốc thiếu: 0`.
3. **Xem hình bằng giọng giả** (khỏi chờ thu): `python giong_gia.py T D`, rồi `python dung.py T D --anh 1,4,8` để chụp khung ở giây 1, 4, 8 vào `D/anh/`. Nhìn ảnh, sửa cho tới khi ưng.
4. **Làm trọn clip có giọng thật**: `python lam_clip.py T D`. Lệnh này kiểm máy rồi tự chạy bước 5 tới 7. Cần làm lẻ từng bước, ví dụ thu lại một câu, thì dùng các lệnh dưới.
5. **Thu giọng**: `python doc_giong.py T D --luot 7`. Muốn nhanh thì mở hai tiến trình `--phan 0/2` và `--phan 1/2`.
6. **Máy nghe lại và chọn lượt**: `python chon_luot.py T D --cham 0/1`, rồi `python chon_luot.py T D`. Câu nào báo `NGHI SAI` nhiều hoặc rõ dưới 0,85 thì viết lại câu, đừng chỉ thu thêm.
7. **Dựng**: `python dung.py T D`. Còn giọng giả thì lệnh này tự dừng. Ra `D/<ma>.mp4`, 1080x1920, 30 khung/giây, khoảng -14 LUFS.
8. Xem lại lưới khung và nghe cả clip trước khi giao. Báo rõ cho người dùng clip đang dùng giọng nào.

## Tệp JSON

- `loi`: câu viết như chữ hiện. Chỗ đọc khác chữ thì ghi `{hai không hai bảy|2027}`.
- `dan`: chữ lớn bật lên. `tai` là cụm chữ trong lời (hoặc 0 để hiện ngay), `mau` là `vang`, `do`, `trang`, `co` là cỡ, `y` thường 15.
- `am`: `["boing", "cụm chữ", lệch giây, độ to]`. Tên có sẵn nằm trong `xuong/am/`.
- `tit`: hai dòng bảng tên, chỉ hiện ở đầu clip. `nghi`: số giây lặng thêm sau câu cho miếng cười.
- `giong` ở cảnh: đổi giọng cho riêng câu đó, ví dụ nhân vật nam nói. Ghi `v4:<mã>@<tốc độ>` là giọng v4.
- `nguon`: tên báo và link. Tên báo hiện trên clip.

`tin/cum-tu.txt`: mỗi câu một dòng, dấu `/` là chỗ được ngắt hơi. Có dòng này thì máy bắt được lượt ngắt sai cụm nghĩa.

## Tệp JS

`canh: [(u, d, w) => {...}]`: `u` là giây trong cảnh, `d` là độ dài, `w('cụm chữ')` là giây mà giọng đọc tới cụm đó. Mọi hành động bám vào `w(...)` nên luôn khớp lời. Hình phải là hàm thuần của thời gian: không dùng `Math.random`, dùng `ng(i)`.

- `N2.cam(x, y, phóng)`: đặt máy quay, gọi đầu cảnh. Toàn cảnh khoảng `(540, 806, 1.03)`; cận mặt phóng 1.2 tới 1.4.
- **Bối cảnh**: `N2.san`, `N2.duong`, `N2.toi` (`boi: 'que'`), `SG.hem`, `SG.pho`, `SG.xang`, `SG.quan` (`'sg'`), `TC.choNoi`, `TC.bep`, `TC.tiem`, `TC.tro` (`'choNoi'`, `'bep'`, `'tiem'`, `'tro'`). Gọi `boiCanh(u, () => { ...nhân vật... })`. Khai tên bối cảnh trong `boi`.
- **Người**: `XOM.ongTu, baNam, anHai, coTho, chuBay, beMi (x, y, cỡ, {...})`. Gốc tọa độ ở bàn chân, y khoảng 1186.
- **Con vật**: `XOM.ven` (chó), `ga, vit, heo, gian, kien, chac` (thằn lằn), `SG.meo`.
- **Đồ vật**: `DD` (lịch, bao thư, lì xì, tiền, xu, bảng, thùng rác, bóng nghĩ...), `SG` (tô hủ tiếu, ly nước, ghế nhựa, xe...), `V2` (tivi, điện thoại, pháo giấy, tia sáng...).

Tùy chọn nhân vật: `u` (bắt buộc), `ve` (`vui cuoi hoang buon gian liec ngo me ngu`), `noi` (mấp máy miệng), `nhin` (-1 tới 1), `lat` (quay sang trái), `di: u * 11` (đi bộ), `ngoi`, `nay_` (nhún), `lac`, `tayT`/`tayP` ([x, y] trong tọa độ nhân vật, y âm là lên; ngang mặt khoảng -400), `kt: [tay trái, tay phải]` với `'xoe'`, `'chi'`, `'nam'`, `'like'`, `truoc: () => {...}` (vẽ đồ cầm trước người).

**Thêm nhân vật**: chép một `nguoiXom({...})` trong `xuong/2d/dien_vien.js`, đổi `toc`, `tocSau`, `ao`, `hoa`, `da`, rồi thêm tên vào dòng `return`. Nên tạo dàn nhân vật riêng cho kênh, đừng để mọi kênh xài chung một mặt.

## Vùng an toàn trên TikTok

Hành động chính nằm trong x 60 tới 960, y 250 tới 1400. Phụ đề ở y khoảng 1310, dòng nguồn khoảng 1450. Dưới nữa bị chữ và nút của TikTok che, chỉ để tiểu cảnh.

## Viết cho người ta coi tới cuối

- Ba giây đầu có chuyện lạ đang xảy ra với một nhân vật, không chào hỏi, không giới thiệu.
- 35 tới 60 giây, 10 tới 12 câu. Mỗi câu một hình mới, đổi cỡ cảnh giữa hai câu liền nhau.
- Câu trọn ý, nghe một lần là hiểu. Tránh câu cụt 2-3 tiếng, dễ bị đọc sượng.
- Đùa nhẹ vào tình huống, không chê người nghèo, không chê ngoại hình, không lấy tai nạn làm trò cười.
- Câu áp chót hỏi một điều ai cũng có người quen để gắn tên.
- Trên hình chỉ nên có một nhóm chữ lớn mỗi lúc. Chữ không đè mặt nhân vật.

## Khi clip là tin thật

- Mỗi con số có ít nhất một nguồn báo chính thống, tốt nhất hai. Không có nguồn thì bỏ, không đoán.
- Hỏi lại từng câu đùa: người coi lướt có hiểu thành tin sai không?
- Không nêu tên người dân, không dùng ảnh hay clip của báo.
- Ghi ngày cụ thể thay cho "hôm nay", "hôm qua".
- Bật nhãn nội dung do AI tạo khi đăng. Người thật phải xem và nghe trọn clip trước khi đăng.
