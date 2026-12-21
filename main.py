import os
import subprocess
from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel

app = FastAPI(title="IYAHIYA BOT HOST API")

# ডাটাবেসের বদলে আপাতত মেমোরি/ফোল্ডার (MVP-এর জন্য)
UPLOAD_DIR = "hosted_bots"
os.makedirs(UPLOAD_DIR, exist_ok=True)
users = {"admin": "admin123"}  # অ্যাডমিন অ্যাকাউন্ট
running_processes = {}

class User(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: User):
    if user.username in users:
        return {"status": "error", "message": "ইউজারনেম আগে থেকেই আছে"}
    users[user.username] = user.password
    os.makedirs(f"{UPLOAD_DIR}/{user.username}", exist_ok=True)
    return {"status": "success", "message": "রেজিস্ট্রেশন সফল হয়েছে!"}

@app.post("/login")
def login(user: User):
    if users.get(user.username) == user.password:
        role = "admin" if user.username == "admin" else "user"
        return {"status": "success", "role": role, "token": f"token_{user.username}"}
    return {"status": "error", "message": "ভুল ইউজারনেম বা পাসওয়ার্ড"}

@app.post("/upload_and_run")
async def upload_bot(username: str = Form(...), lang: str = Form(...), file: UploadFile = File(...)):
    user_folder = f"{UPLOAD_DIR}/{username}"
    os.makedirs(user_folder, exist_ok=True)
    file_path = f"{user_folder}/{file.filename}"
    
    with open(file_path, "wb") as f:
        f.write(await file.read())
    
    # আগের প্রসেস থাকলে বন্ধ করা
    if username in running_processes:
        running_processes[username].terminate()
    
    # Python বা PHP রান করা
    if lang == "python":
        proc = subprocess.Popen(["python3", file_path])
    elif lang == "php":
        proc = subprocess.Popen(["php", file_path])
    else:
        return {"status": "error", "message": "শুধু python বা php সাপোর্ট করে"}
        
    running_processes[username] = proc
    return {"status": "success", "message": f"{file.filename} ({lang}) চালু হয়েছে!"}

@app.post("/stop_bot")
def stop_bot(username: str = Form(...)):
    if username in running_processes:
        running_processes[username].terminate()
        del running_processes[username]
        return {"status": "success", "message": "বট বন্ধ করা হয়েছে"}
    return {"status": "error", "message": "কোনো বট চলছে না"}

@app.get("/admin/stats")
def admin_stats():
    return {
        "total_users": len(users),
        "active_bots": list(running_processes.keys())
    }
