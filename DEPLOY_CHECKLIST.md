# Deploy Checklist

Checklist nay toi uu de ban copy-paste va deploy bot len Railway.

## 1. Kiem tra file `.env` local

Dam bao ban da dien du cac bien:

```env
API_ID=your_api_id
API_HASH=your_api_hash
PHONE_NUMBER=+84xxxxxxxxx
SESSION_NAME=mirror_session
STRING_SESSION=
SOURCE_CHANNEL=@your_source_channel
TARGET_CHANNELS=@your_target_1,@your_target_2
```

## 2. Tao `STRING_SESSION`

Chay local:

```powershell
python generate_string_session.py
```

Copy chuoi duoc in ra, roi dan vao `.env`:

```env
STRING_SESSION=paste_your_string_session_here
```

## 3. Khoi tao git neu repo chua co

```powershell
git init
git add .
git commit -m "Initial Telegram mirror bot"
```

## 4. Day code len GitHub

```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

Neu repo da co remote roi thi chi can:

```powershell
git add .
git commit -m "Update deploy config"
git push
```

## 5. Tao project tren Railway

1. Mo `https://railway.app`
2. Chon `New Project`
3. Chon `Deploy from GitHub repo`
4. Chon repo cua ban

## 6. Them bien moi truong tren Railway

Copy-paste cac bien sau vao tab Variables:

```env
API_ID=your_api_id
API_HASH=your_api_hash
PHONE_NUMBER=+84xxxxxxxxx
STRING_SESSION=paste_your_string_session_here
SOURCE_CHANNEL=@your_source_channel
TARGET_CHANNELS=@your_target_1,@your_target_2
```

Khong can them `SESSION_NAME` tren Railway neu da dung `STRING_SESSION`.

## 7. Dat start command

Neu Railway hoi lenh start, dung:

```bash
python bot.py
```

Ban cung da co san [Procfile](/d:/Dev/bot-tele/Procfile:1):

```text
worker: python bot.py
```

## 8. Kiem tra log

Sau khi deploy, vao tab logs va xac nhan co cac dong tuong tu:

```text
Monitoring source channel: ...
Reposting new posts to 2 target channels
```

## 9. Test that

Dang 1 bai moi vao `SOURCE_CHANNEL`, kiem tra xem ca 2 kenh trong `TARGET_CHANNELS` co nhan bai hay khong.

## 10. Moi lan cap nhat code

```powershell
git add .
git commit -m "Your update message"
git push
```

Railway se tu deploy lai.
