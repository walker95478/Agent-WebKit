"""Offline unit + security tests. No network access required."""
import importlib.util
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name, rel):
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cnkit = load("cnkit", "skills/muse-cnkit/scripts/cnkit.py")
xkit = load("xkit", "skills/muse-xkit/scripts/xkit.py")


class TestCnkitRouting(unittest.TestCase):
    def test_extract_url_from_share_text(self):
        self.assertEqual(
            cnkit.extract_url("复制打开抖音 https://v.douyin.com/abc/ 好看"),
            "https://v.douyin.com/abc/")
        self.assertIsNone(cnkit.extract_url("no link here"))

    def test_detect_platform(self):
        cases = {
            "https://mp.weixin.qq.com/s/x": "wechat",
            "http://xhslink.com/o/x": "xhs",
            "https://xhslink.cn/o/x": "xhs",
            "https://www.xiaohongshu.com/explore/1": "xhs",
            "https://zhuanlan.zhihu.com/p/1": "zhihu",
            "https://weibo.com/1/abc": "weibo",
            "https://www.bilibili.com/video/BV1": "bilibili",
            "https://b23.tv/abc": "bilibili",
            "https://v.douyin.com/abc/": "douyin",
            "https://www.toutiao.com/article/1/": "toutiao",
            "https://example.com/": "web",
        }
        for url, want in cases.items():
            self.assertEqual(cnkit.detect_platform(url), want, url)

    def test_ssrf_guard(self):
        self.assertIsNotNone(cnkit.guard_public_url("http://127.0.0.1/admin"))
        self.assertIsNotNone(cnkit.guard_public_url("http://[::1]/"))
        self.assertIsNotNone(
            cnkit.guard_public_url("https://user:pass@example.com/"))
        self.assertIsNotNone(cnkit.guard_public_url("file:///etc/passwd"))

    def test_wechat_picture_post_parse(self):
        page = ('<meta property="og:title" content="T">'
                '<meta property="og:description" content="line1\\x0aline2 '
                + "x" * 200 + '">'
                '<img src="https://mmbiz.qpic.cn/a/0">'
                "create_time: '1797234227'")
        title, author, pub, text, images, verify = cnkit._wechat_parse("u", page)
        self.assertEqual(title, "T")
        self.assertIn("line1\nline2", text)
        self.assertEqual(images, ["https://mmbiz.qpic.cn/a/0"])
        self.assertFalse(verify)

    def test_html_to_text_strips_script(self):
        text, _ = cnkit.html_to_text(
            "<p>hello</p><script>alert(1)</script><p>world</p>")
        self.assertIn("hello", text)
        self.assertNotIn("alert", text)

    def test_capabilities_honest(self):
        self.assertIn("blocked", cnkit.CAPABILITIES["xhs"]["read"])
        self.assertIn("not implemented",
                      cnkit.CAPABILITIES["wechat_channels"]["read"])


class TestXkitOffline(unittest.TestCase):
    def test_tweet_url_regex(self):
        m = xkit.TWEET_URL_RE.search("https://x.com/jack/status/20")
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), "jack")
        self.assertEqual(m.group(2), "20")


class TestInstaller(unittest.TestCase):
    def test_install_status_no_overwrite(self):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            target = os.path.join(td, "skills")
            r = subprocess.run(
                [sys.executable, os.path.join(ROOT, "scripts/install.py"),
                 "install", "muse-cnkit", "--target", target],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.exists(
                os.path.join(target, "muse-cnkit/SKILL.md")))
            # second install without --force must skip, not overwrite
            r = subprocess.run(
                [sys.executable, os.path.join(ROOT, "scripts/install.py"),
                 "install", "muse-cnkit", "--target", target],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertIn("skip", r.stdout)
            r = subprocess.run(
                [sys.executable, os.path.join(ROOT, "scripts/install.py"),
                 "status", "--target", target],
                capture_output=True, text=True)
            self.assertIn("up to date", r.stdout)
            self.assertIn("not installed", r.stdout)  # muse-xkit


if __name__ == "__main__":
    unittest.main()
