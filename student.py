# تین فایل کلاس Student را تعریف می کند
# هدف: نمایش یک دانش آموز با نام و فهرست نمره ها + محاسبه میانگین

class Student:
    """Represents a student with a name and a list of scores."""

    def __init__(self, name):
        # سازنده کلاس فقط نام دانش آموز و لیست خالی نمره ها را تنظیم می کند
        self.name = name
        self.scores = []

    def add_score(self, score):
        """Add a score for the student."""
        # یک نمره جدید به لیست اضافه می کند
        self.scores.append(score)

    @property
    def average(self):
        """Return the average score."""
        # اگر نمره ای نبود، میانگین صفر در نظر می گیریم
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def to_dict(self):
        """Return dict for JSON serialization."""
        # تبدیل شی به دیکشنری برای ذخیره در JSON
        return {
            "name": self.name,
            "scores": self.scores
        }
