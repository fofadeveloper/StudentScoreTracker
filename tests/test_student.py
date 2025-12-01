# تست کلاس Student

from student import Student


def test_add_score():
    # تست اضافه شدن نمره
    s = Student("Fazel")
    s.add_score(90)
    assert s.scores[0] == 90


def test_average():
    # تست محاسبه میانگین
    s = Student("Ali")
    s.add_score(10)
    s.add_score(20)
    assert s.average == 15
