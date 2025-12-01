# این فایل مدیریت ذخیره سازی JSON را بر عهده دارد
# مسئولیت: بارگذاری و ذخیره دانش آموزان

import json
import os


# ساخت مسیر فایل JSON به صورت مطمئن
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'students.json')


def load_students():
    """Load students list form JSON"""
    # اگر فایل وجود نداشت یا خالی بود، لیست خالی برگردان
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        # اگر فایل خراب باشد برنامه را نریزیم
        return []


def save_students(students):
    """Save students list do JSON"""
    # ذخیره سازی دیکشنری دانش آموزان در JSON
    with open(DATA_FILE, 'w') as f:
        json.dump(students, f, indent=2)
