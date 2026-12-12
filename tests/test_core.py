import os
import tempfile
import unittest
from datetime import datetime, timedelta

from flow.models import TodoItem
from flow.store import UserManager


class TestTodoItem(unittest.TestCase):
    def test_round_trip(self):
        item = TodoItem(1, "交实验报告", "instant", datetime(2026, 12, 12, 20, 30))
        data = item.to_dict()
        back = TodoItem.from_dict(data)
        self.assertEqual(back.id, 1)
        self.assertEqual(back.note, "交实验报告")
        self.assertEqual(back.date1, datetime(2026, 12, 12, 20, 30))
        self.assertFalse(back.completed)

    def test_timeless_has_no_dates(self):
        item = TodoItem(2, "随便想想", "timeless")
        self.assertIsNone(item.to_dict()["date1"])
        self.assertIsNone(item.to_dict()["date2"])

    def test_long_item_keeps_both_dates(self):
        start = datetime(2026, 12, 1, 9, 0)
        end = start + timedelta(days=3)
        item = TodoItem(3, "课程设计", "long", start, end)
        back = TodoItem.from_dict(item.to_dict())
        self.assertEqual(back.date2, end)

    def test_time_info_returns_three_strings(self):
        item = TodoItem(4, "明天的事", "instant", datetime.now() + timedelta(days=1))
        info = item.get_time_info()
        self.assertEqual(len(info), 3)
        self.assertTrue(all(isinstance(part, str) for part in info))


class TestUserManager(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old_cwd = os.getcwd()
        os.chdir(self.tmp.name)          # UserManager 把 json 写在当前目录

    def tearDown(self):
        os.chdir(self.old_cwd)
        self.tmp.cleanup()

    def test_register_then_login(self):
        manager = UserManager()
        ok, _ = manager.register("blinvo", "pw123456")
        self.assertTrue(ok)
        ok, _ = manager.login("blinvo", "pw123456")
        self.assertTrue(ok)
        self.assertEqual(manager.current_user, "blinvo")

    def test_wrong_password_rejected(self):
        manager = UserManager()
        manager.register("blinvo", "pw123456")
        ok, _ = manager.login("blinvo", "wrong")
        self.assertFalse(ok)

    def test_duplicate_register_rejected(self):
        manager = UserManager()
        manager.register("blinvo", "pw123456")
        ok, _ = manager.register("blinvo", "another")
        self.assertFalse(ok)

    def test_password_is_hashed_not_stored_plain(self):
        manager = UserManager()
        manager.register("blinvo", "pw123456")
        with open("users.json", encoding="utf-8") as f:
            raw = f.read()
        self.assertNotIn("pw123456", raw)


if __name__ == "__main__":
    unittest.main()
