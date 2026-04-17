# Telegram Channel Mirror Bot

Ban gap dung gioi han cua Telegram Bot API: neu khong them bot vao kenh chinh thi bot khong the nghe bai moi trong kenh do.

Vi vay project nay da duoc doi sang cach chay bang chinh tai khoan Telegram cua ban. Script se dang nhap bang so dien thoai cua ban, theo doi kenh chinh, roi tu dong chuyen bai moi sang kenh phu.

## Cach nay giai quyet duoc gi

- Khong can them bot lam admin o kenh chinh.
- Chi can tai khoan Telegram cua ban nhin thay duoc kenh chinh.
- Tu dong chuyen bai moi tu kenh chinh sang kenh phu.

## Luu y quan trong

- Day khong con la bot theo kieu `@BotFather`.
- Script dang nhap bang tai khoan Telegram cua ban thong qua `API_ID` va `API_HASH`.
- Lan dau chay, Telegram se gui ma dang nhap ve app Telegram cua ban hoac SMS.
- Tai khoan cua ban can co quyen dang bai vao kenh phu.

## Can chuan bi

1. Vao `https://my.telegram.org`.
2. Dang nhap bang so dien thoai cua ban.
3. Vao muc `API development tools`.
4. Tao ung dung de lay:
   - `API_ID`
   - `API_HASH`

`API_ID` va `API_HASH` khong lay trong BotFather. Chung chi lay duoc trong trang `my.telegram.org` cua chinh tai khoan Telegram cua ban.

## Cai dat

### 1. Tao file moi truong

Copy `.env.example` thanh `.env` roi dien thong tin that:

```env
API_ID=12345678
API_HASH=api_hash_cua_ban
PHONE_NUMBER=+84901234567
SESSION_NAME=mirror_session
STRING_SESSION=
SOURCE_CHANNEL=@kenh_chinh
TARGET_CHANNELS=@kenh_phu_1,@kenh_phu_2
```

Ban co the dung:

- `@tenkenh` neu kenh la public
- ID dang `-100xxxxxxxxxx` neu ban muon dung chat id
- `TARGET_CHANNELS` la danh sach cac kenh dich, ngan cach boi dau phay

### 2. Cai thu vien

Neu may ban chua cai Python, hay cai truoc tu `https://www.python.org/downloads/windows/`.

Sau khi cai xong, mo PowerShell moi roi kiem tra:

```powershell
python --version
```

Neu lenh tren van khong chay, thu:

```powershell
py --version
```

Neu ca `python` va `py` deu khong chay, thuong la Python chua duoc cai dung hoac chua them vao `PATH`.

Cach 1: neu may nhan `python`

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Cach 2: neu may nhan `py`

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

### 3. Chay script

```powershell
python bot.py
```

Lan dau chay, script se yeu cau ban nhap ma xac minh dang nhap Telegram. Sau khi dang nhap thanh cong, file session se duoc tao trong thu muc project va nhung lan sau thuong khong can dang nhap lai.

## Cach hoat dong

- Script lang nghe bai moi trong `SOURCE_CHANNEL`
- Moi bai moi se duoc dang lai sang tat ca kenh trong `TARGET_CHANNELS`
- Nguoi gui goc se khong hien o kenh phu vi script khong dung lenh forward nua

## Neu muon dung voi kenh private

- Tai khoan Telegram cua ban phai da tham gia kenh chinh.
- Tai khoan cua ban phai co quyen dang bai trong kenh phu.
- Thuong nen dung chat id cho on dinh hon username.

## Cac file trong project

- `bot.py`: script chinh
- `generate_string_session.py`: tao `STRING_SESSION` de deploy len server
- `Procfile`: cau hinh start command cho nen tang deploy
- `DEPLOY_CHECKLIST.md`: checklist deploy copy-paste tung buoc
- `.env.example`: mau cau hinh
- `.gitignore`: tranh day `.env`, `.venv`, file session len GitHub
- `requirements.txt`: thu vien can cai

## Han che hien tai

- Album nhieu anh/video se duoc giu thanh mot nhom khi dang lai.
- Neu kieu bai viet qua dac biet, ban co the can them xu ly rieng.

## Deploy 24/7

Ban khong nen chay bot bang may tinh ca nhan neu muon no on dinh 24/7. Cach de nhat cho project nay la deploy len Railway.

### Vi sao nen dung Railway

- Phu hop voi bot Python chay lien tuc
- Co giao dien de set bien moi truong
- De deploy tu GitHub

### Buoc 1: tao `STRING_SESSION`

De deploy len server, nen dung `STRING_SESSION` thay vi file session local.

Chay local:

```powershell
python generate_string_session.py
```

Script se in ra mot chuoi dai. Copy chuoi do va luu vao bien moi truong `STRING_SESSION`.

Khi da co `STRING_SESSION`, ban khong can dua file session len server nua.

### Buoc 2: day code len GitHub

- Tao repository GitHub
- Push code cua project len

### Buoc 3: tao project tren Railway

1. Vao `https://railway.app`
2. Dang nhap
3. Chon `New Project`
4. Chon `Deploy from GitHub repo`
5. Chon repo cua ban

### Buoc 4: cau hinh tren Railway

Them cac bien moi truong:

```env
API_ID=...
API_HASH=...
PHONE_NUMBER=...
STRING_SESSION=...
SOURCE_CHANNEL=@kenh_chinh
TARGET_CHANNELS=@kenh_phu_1,@kenh_phu_2
```

Ban co the bo trong `SESSION_NAME` khi dung `STRING_SESSION`.

### Buoc 5: start command

Tren Railway, dat lenh chay:

```bash
python bot.py
```

### Buoc 6: redeploy

Sau khi deploy xong, bot se chay lien tuc tren server. Moi khi ban update code va push len GitHub, Railway co the tu deploy lai.

## Lua chon khac

Neu ban khong muon dung Railway, co the dung:

- Render: cung de deploy, nhung phu hop hon khi ban quen voi background worker
- VPS Windows/Linux: linh hoat nhat, nhung ban tu quan ly server

Voi project hien tai, Railway la de bat dau nhat.

## Xu ly loi thuong gap

- Khong tim thay kenh:
  - Kiem tra lai `SOURCE_CHANNEL` va `TARGET_CHANNELS`
  - Thu doi sang chat id `-100xxxxxxxxxx`
- Khong forward duoc sang kenh phu:
  - Kiem tra tai khoan cua ban co quyen dang bai o kenh phu khong
- Chay lan dau bi hoi ma:
  - Day la binh thuong, Telegram dang xac minh phien dang nhap moi
- Loi `.venv\Scripts\Activate.ps1`:
  - Thu muc `.venv` chua duoc tao vi lenh `python -m venv .venv` da that bai truoc do
- Loi `pip` khong duoc nhan:
  - Dung `python -m pip` hoac `py -m pip` thay vi goi truc tiep `pip`
- Neu PowerShell chan script:
  - Chay `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
- Deploy len server nhung bi yeu cau dang nhap lai:
  - Tao `STRING_SESSION` bang file `generate_string_session.py` va dua no vao bien moi truong
