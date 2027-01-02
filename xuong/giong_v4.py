"""Giọng VieNeu v4 (chạy trên máy chủ của họ, lời đọc được gửi lên đó). Trong tệp tin ghi "giong": "v4:dang-quan@1.2" (mã giọng @ tốc độ).
Phần miễn phí mỗi ngày 3.000 ký tự, 20 lần gọi: đủ chừng 2 tới 3 clip ngắn. Sổ đếm ở ~/.cache/giong-v4.json; gần hết thì dừng,
không gọi cố (gọi cố bị khóa nhiều ngày)."""
import json, io, time, pathlib, urllib.request, urllib.error, datetime
import numpy as np, soundfile as sf
SO = pathlib.Path.home()/'.cache/giong-v4.json'; KY_TU, LAN = 2800, 19
def doc(c, giong):
    ma, _, nhanh = giong[3:].partition('@'); ngay = (datetime.datetime.utcnow()+datetime.timedelta(hours=7)).strftime('%Y-%m-%d')
    so = json.loads(SO.read_text()) if SO.exists() else {}; kt, lan = so.get(ngay, [0, 0])
    if kt+len(c) > KY_TU or lan+1 > LAN: raise SystemExit(f'Hết phần miễn phí giọng v4 hôm nay ({kt} ký tự, {lan} lần). Dùng giọng v3 hoặc chờ sau 0h.')
    r = urllib.request.Request('https://api.vieneu.io/api/v1/free/audio/speech', json.dumps({'input': c, 'voice': ma, 'speed': float(nhanh or 1), 'response_format': 'wav'}, ensure_ascii=False).encode(), {'Content-Type': 'application/json', 'User-Agent': 'hoat-hinh-2d-viet'})
    print(f'Gửi {len(c)} ký tự lên máy chủ VieNeu v4, giọng {ma}', flush=True)
    try: b = urllib.request.urlopen(r, timeout=90).read()
    except urllib.error.HTTPError as e: raise SystemExit(f'Giọng v4 từ chối ({e.code}): {e.read().decode()[:400]}')
    except OSError as e: raise SystemExit(f'Không gọi được máy chủ giọng v4, xem lại mạng: {e}')
    SO.parent.mkdir(exist_ok=True); SO.write_text(json.dumps({ngay: [kt+len(c), lan+1]}), encoding='utf-8'); time.sleep(3)
    x, sr = sf.read(io.BytesIO(b), dtype='float32'); return (x if x.ndim == 1 else x.mean(1)), sr
def doc_gop(ds, giong):
    """Đọc nhiều câu trong một lần gọi cho đỡ tốn lượt: chen quãng nghỉ [1.5] giữa các câu rồi cắt tại quãng lặng dài. Trả về [(tiếng, sr)] đúng thứ tự."""
    x, sr = doc(' [1.5] '.join(ds), giong); b = int(.01*sr); e = np.abs(x[:len(x)//b*b]).reshape(-1, b).max(1) > .012
    k = np.where(e)[0]; cat = [(a, c) for a, c in zip(k[:-1], k[1:]) if c-a > 1]; cat = sorted(sorted(cat, key=lambda v: v[0]-v[1])[:len(ds)-1]); lang = [c-a for a, c in cat]; kem = sorted((c-a for a, c in zip(k[:-1], k[1:]) if (a, c) not in cat), reverse=True)[:1]
    if len(ds) > 1 and (len(cat) < len(ds)-1 or min(lang) < 90 or kem and kem[0] > min(lang)*.8): raise SystemExit(f'Giọng v4: không tách được câu chắc chắn (quãng lặng {lang}, kế tiếp {kem})')
    d = [k[0]]+[c for _, c in cat]; c = [a for a, _ in cat]+[k[-1]]
    return [(x[max(0, a*b-int(.03*sr)):(z+1)*b+int(.09*sr)], sr) for a, z in zip(d, c)]
