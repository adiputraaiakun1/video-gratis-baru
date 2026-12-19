import os
import re
import tempfile
import time
import unittest
from unittest import mock

import config
import handlers
import storage
import tokens


class TestGratisBot(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self._orig_state_file = config.STATE_FILE
        config.STATE_FILE = os.path.join(self._tmpdir.name, "state_test.json")
        with storage.state_lock:
            storage.app_state["users"] = {}
            storage.app_state["auto_delete_jobs"] = []
            storage.app_state["last_batch"] = None
            storage.app_state["auto_process_seconds"] = 15
        with handlers.upload_lock:
            handlers.reset_draft_unlocked()
        handlers.set_bot_username("test_gratis_bot")

    def tearDown(self):
        config.STATE_FILE = self._orig_state_file
        self._tmpdir.cleanup()

    def test_required_groups_and_website(self):
        expected = [
            ("https://t.me/+fnNxlt3bSJIxNjA9", "Grup 1"),
            ("https://t.me/+LULp3FniwEY1ZmI1", "Asupan 1"),
            ("https://t.me/+3sCKQI_813gwOTA1", "Asupan 2"),
            ("https://t.me/+Syq6cn9VonsyYjk9", "Colay 1"),
            ("https://t.me/+Bm_FgV3H-kY3YzM1", "VGK"),
            ("https://t.me/+s8EQsG6Gke9hMzQ1", "Koleksi"),
            ("https://t.me/+h9ddDZJ2Nx00M2Y1", "Viral"),
        ]
        actual = [(g["link"], g["name"]) for g in config.REQUIRED_GROUPS]
        self.assertEqual(actual, expected)
        self.assertEqual(config.WEBSITE_URL, "https://zonanyaman.web.id/filmku/movie.php?slug=hot-vgk-new-enak-banget-d7562")

    def test_random_duration_range(self):
        tok = tokens.encode_video_token(8658916296, 50)
        seen = set()
        for uid in range(1, 400):
            d = handlers.get_random_duration(uid, tok)
            self.assertRegex(d, r"^\d{2}:\d{2}$")
            mm, ss = map(int, d.split(":"))
            self.assertTrue(40 <= mm <= 59 and 0 <= ss <= 59)
            self.assertEqual(d, handlers.get_random_duration(uid, tok))
            seen.add(d)
        self.assertGreater(len(seen), 250)

    def test_start_shows_7_groups_and_deliver_schedules_autodelete(self):
        tok = tokens.encode_video_token(8658916296, 777)
        start_msgs = []
        with mock.patch("tg_api.send_msg", side_effect=lambda cid, text, reply_markup=None, **kw: start_msgs.append((cid, text, reply_markup))):
            handlers.handle_start({"from": {"id": 999, "username": "uji", "language_code": "id"}}, tok)
        rows = start_msgs[0][2]["inline_keyboard"]
        self.assertEqual(len(rows), 5)
        self.assertEqual(sum(len(r) for r in rows[:-1]), 7)
        self.assertEqual(rows[-1][0]["callback_data"], f"cek_{tok}")

        copies = []
        with mock.patch("tg_api.tg_api", side_effect=lambda m, p=None, **kw: copies.append((m, p)) or {"message_id": 505}):
            handlers.deliver_free_video({"id": 999, "first_name": "Andi <b>", "language_code": "id"}, tok, {"chat_id": 8658916296, "msg_id": 777})
        self.assertEqual(copies[0][0], "copyMessage")
        self.assertIn("Andi &lt;b&gt;", copies[0][1]["caption"])
        self.assertIn("1 jam", copies[0][1]["caption"])
        self.assertEqual(len(copies[0][1]["reply_markup"]["inline_keyboard"]), 2)
        self.assertEqual(len(storage.app_state["auto_delete_jobs"]), 1)
        delta = storage.app_state["auto_delete_jobs"][0]["delete_at_ts"] - int(time.time())
        self.assertTrue(3590 <= delta <= 3610)

    def test_reject_wrong_role_token(self):
        orig_flag = config.ROLE_FLAG
        try:
            config.ROLE_FLAG = 0x01
            other = tokens.encode_video_token(8658916296, 55, use_channel=False)
        finally:
            config.ROLE_FLAG = orig_flag
        self.assertIsNone(tokens.decode_video_token(other))

    def test_batch_100_then_20_no_mix(self):
        sent_msgs = []
        sent_files = []
        orig_delay = config.BATCH_DELAY_SECONDS
        config.BATCH_DELAY_SECONDS = 0.0
        try:
            with mock.patch("tg_api.send_msg", side_effect=lambda cid, text, **kw: sent_msgs.append(text) or {"message_id": len(sent_msgs)}),                  mock.patch("tg_api.edit_msg", return_value={"message_id": 1}),                  mock.patch("tg_api.tg_send_file", side_effect=lambda cid, fn, fb, **kw: sent_files.append(fb.decode("utf-8"))):
                with handlers.upload_lock:
                    handlers.draft_upload["draft_id"] = "cccc3333"
                    handlers.draft_upload["owner_chat_id"] = 8658916296
                    handlers.draft_upload["videos"] = [{"chat_id": 8658916296, "msg_id": 1000 + i} for i in range(100)]
                handlers.process_batch("cccc3333", 8658916296, status_msg_id=10, trigger="manual")
                self.assertEqual(len(sent_msgs), 5)
                self.assertEqual(len(sent_files[0].splitlines()), 100)

                sent_files.clear()
                with handlers.upload_lock:
                    handlers.draft_upload["draft_id"] = "dddd4444"
                    handlers.draft_upload["videos"] = [{"chat_id": 8658916296, "msg_id": 2000 + i} for i in range(20)]
                handlers.process_batch("dddd4444", 8658916296, status_msg_id=11, trigger="auto")
                self.assertEqual(len(sent_files[0].splitlines()), 20)
        finally:
            config.BATCH_DELAY_SECONDS = orig_delay


if __name__ == "__main__":
    unittest.main()
