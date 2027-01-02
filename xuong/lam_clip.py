"""Làm trọn clip có giọng đọc thật bằng một lệnh. Chỉ dùng thư viện có sẵn của Python, chạy được khi chưa cài gì.
  python lam_clip.py --kiem                                 kiểm máy, in lệnh cài món còn thiếu
  python lam_clip.py ../tin/<ma>.json <thư mục dựng>        thu giọng, máy nghe lại, chọn lượt, dựng ra mp4
  --luot 7: số lượt thu mỗi câu. --phan 2: số tiến trình thu song song.
Môi trường Python đặt chỗ khác thì chỉ đường bằng biến GIONG_PY và DUNG_PY."""
import sys, os, shutil, subprocess, argparse, pathlib, json
O = pathlib.Path(__file__).resolve().parent; G = O.parent; WIN = os.name == 'nt'
for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8', errors='replace')
MT = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONIOENCODING': 'utf-8'}      # Windows: đọc ghi tiếng Việt không vỡ chữ
def py(ten, bien): return os.environ.get(bien) or str(G/ten/('Scripts/python.exe' if WIN else 'bin/python'))
GIONG, DUNG = py('.giong', 'GIONG_PY'), py('.dung', 'DUNG_PY')
def chay_duoc(*c):
    try: return subprocess.run(c, cwd=O, env=MT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180).returncode == 0
    except (OSError, subprocess.TimeoutExpired): return False
def v4_het(tin):                      # mọi lời đọc đều dùng giọng v4 thì không cần cài bộ đọc v3
    T = json.load(open(tin, encoding='utf-8')); return all(k.get('giong', T['giong']).startswith('v4:') for k in T['canh'])
def kiem(can_v3=True):
    tao = 'py -3.12' if WIN else 'python3.12'; pip = lambda m: f'{m}{chr(92)}Scripts{chr(92)}python.exe -m pip install' if WIN else f'{m}/bin/python -m pip install'
    co = lambda ten, mo: f'tìm đúng gói {ten} cho máy này: {mo}'
    V = [('ffmpeg, ghép hình với tiếng', bool(shutil.which('ffmpeg')), co('ffmpeg', 'winget install Gyan.FFmpeg' if WIN else 'brew install ffmpeg' if sys.platform == 'darwin' else 'sudo apt install ffmpeg')),
         ('Node.js 18 trở lên', chay_duoc('node', '-e', 'process.exit(+process.versions.node.split(".")[0]<18?1:0)'), 'tải ở https://nodejs.org'),
         ('Chromium để chụp hình', chay_duoc('node', '-e', 'process.exit(require("fs").existsSync(require("playwright").chromium.executablePath())?0:1)'), 'npm install, rồi npx playwright install chromium'),
         ('Giọng đọc VieNeu-TTS', chay_duoc(GIONG, '-c', 'import vieneu,soundfile,parselmouth'), f'{tao} -m venv .giong, rồi {pip(".giong")} "vieneu>=3.9.1" soundfile numpy "numba>=0.61" "llvmlite>=0.44" praat-parselmouth'),
         ('Máy nghe lại faster-whisper', chay_duoc(DUNG, '-c', 'import faster_whisper,soundfile,parselmouth'), f'{tao} -m venv .dung, rồi {pip(".dung")} faster-whisper soundfile numpy praat-parselmouth')]
    if not can_v3: V.pop(3)
    for ten, ok, cai in V: print(('CÓ    ' if ok else 'THIẾU ')+ten+('' if ok else '\n        cài: '+cai))
    thieu = sum(not ok for _, ok, _ in V)
    print('Đủ đồ nghề, làm được clip có giọng đọc.' if not thieu else f'Còn thiếu {thieu} món. Chạy lệnh cài ở thư mục {G}. Chưa đủ thì CHƯA làm được clip có giọng đọc: báo người dùng, đừng giao clip giọng giả.')
    if can_v3 and not V[3][1]: print('Chưa muốn cài giọng đọc? Có thể dùng giọng v4 chạy trên máy chủ VieNeu, lời đọc được gửi lên đó. Hỏi người dùng trước, rồi xem mục giọng v4 trong README.')
    return not thieu
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('tin', nargs='?'); p.add_argument('dir', nargs='?'); p.add_argument('--kiem', action='store_true'); p.add_argument('--luot', type=int, default=7); p.add_argument('--phan', type=int, default=1); a = p.parse_args()
    v4 = bool(a.tin) and v4_het(a.tin)
    if not kiem(not v4): sys.exit(1)
    if a.kiem: sys.exit()
    if not a.tin or not a.dir: p.error('cần tệp tin .json và thư mục dựng')
    T, D = str(pathlib.Path(a.tin).resolve()), str(pathlib.Path(a.dir).resolve())
    def buoc(ten, *c):
        print('\n== '+ten, flush=True)
        if subprocess.run([str(x) for x in c], cwd=O, env=MT).returncode: sys.exit(f'Dừng ở bước: {ten}. Sửa lỗi ở trên rồi chạy lại đúng lệnh này, các lượt đã thu được giữ nguyên.')
    buoc('Soát mốc chữ', DUNG, 'soat_moc.py', T)
    print('\n== Thu giọng thật'+('' if v4 else '. Lần đầu máy tải mô hình giọng, khá lâu'), flush=True)
    P = [subprocess.Popen([DUNG if v4 else GIONG, 'doc_giong.py', T, D, '--luot', str(a.luot), '--phan', f'{i}/{a.phan}'], cwd=O, env=MT) for i in range(a.phan)]
    if any([q.wait() for q in P]): sys.exit('Dừng ở bước thu giọng. Xem lỗi ở trên.')
    buoc('Máy nghe lại', DUNG, 'chon_luot.py', T, D, '--cham', '0/1'); buoc('Chọn lượt hay nhất', DUNG, 'chon_luot.py', T, D); buoc('Dựng hình, ghép tiếng', DUNG, 'dung.py', T, D)
    print('\nXong. Nghe trọn clip bằng tai trước khi đăng.')
