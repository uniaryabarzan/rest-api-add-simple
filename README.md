# Simple Addition API (No Architecture Layers)

نسخه ساده و تک‌فایلی برای آشنایی اولیه با FastAPI قبل از ورود به جداسازی لایه‌ها.

## راه‌اندازی محیط مجازی و نصب وابستگی‌ها
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

## نحوه اجرا
uvicorn main:app --reload --port 8000

## مستندات نقاط پایانی (API Endpoints)
- `GET /health`: بررسی سلامت سرویس (نمونه درخواست و پاسخ)
- `POST /add`: جمع دو عدد (نمونه ورودی JSON و خروجی)