# IYAHIYA BOT HOST — MVP Project

## ফোল্ডার স্ট্রাকচার
- `backend/`
  - `main.py` — FastAPI ব্যাকএন্ড সার্ভার (Open Registration, Login, Python/PHP Bot Runner, Admin Stats)
  - `requirements.txt` — প্রয়োজনীয় Python প্যাকেজ
- `android-app/`
  - `www/index.html` — ডার্ক থিম Android App UI
  - `.github/workflows/build-apk.yml` — GitHub Actions দিয়ে APK বিল্ড করার অটোমেশন ফাইল

## সেটআপ নিয়ম
1. **Backend:** `backend/` ফোল্ডারের ফাইলগুলো একটি GitHub রিপোজিটরিতে আপলোড করে Render বা Koyeb-এ ডিপ্লয় করুন। Start Command: `uvicorn main:app --host 0.0.0.0 --port 10000`
2. **Android APK:** `android-app/` ফোল্ডারের ভেতরের ফাইলগুলো আরেকটি GitHub রিপোজিটরিতে আপলোড করুন। `www/index.html`-এ আপনার ডিপ্লয় করা ব্যাকএন্ড লিংকটি (`API_URL`) বসিয়ে Commit করুন।
3. GitHub-এর **Actions** ট্যাব থেকে ৩–৫ মিনিট পর `IYAHIYA-BOT-HOST-APK` ডাউনলোড করে নিন।
