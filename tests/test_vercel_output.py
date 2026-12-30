import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "vercel_output", Path(__file__).resolve().parent.parent / "site" / "vercel_output.py")
vo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(vo)


class VercelOutputTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        site, self.out = Path(tmp.name, "site"), Path(tmp.name, "out")
        site.mkdir()
        for name in ("index.html", "index.html.md", "sumário.html", "sumário.html.md", "404.html"):
            (site / name).write_text(name, encoding="utf-8")
        vo.main(site, self.out)
        self.routes = json.loads((self.out / "config.json").read_text(encoding="utf-8"))["routes"]

    def matching(self, path):
        return [r for r in self.routes
                if "Link" in r.get("headers", {}) and "has" not in r and re.search(r["src"], path)]

    def test_each_page_gets_its_own_markdown_link(self):
        for path, md in (("/", "/index.html.md"), ("/index.html", "/index.html.md"),
                         ("/sum%C3%A1rio.html", "/sum%C3%A1rio.html.md"),
                         ("/sumário.html", "/sum%C3%A1rio.html.md")):
            found = self.matching(path)
            self.assertEqual(len(found), 1, path)
            self.assertTrue(found[0]["headers"]["Link"].startswith(f"<{md}>"))
            self.assertEqual(found[0]["headers"]["Vary"], "Accept")

    def test_markdown_names_the_page_as_canonical(self):
        for page, paths in ((vo.BASE_URL, ("/index.html.md",)),
                            (vo.BASE_URL + "sum%C3%A1rio.html", ("/sum%C3%A1rio.html.md", "/sumário.html.md"))):
            canonical = f'<{page}>; rel="canonical"'
            for path in paths:
                found = self.matching(path)
                self.assertEqual(len(found), 1, path)
                self.assertTrue(found[0]["headers"]["Link"].startswith(canonical))
                self.assertTrue(found[0]["continue"])
                self.assertLess(self.routes.index(found[0]), self.routes.index({"handle": "filesystem"}))
            dest = paths[0]
            negotiated = [r for r in self.routes if r.get("dest") == dest]
            self.assertTrue(negotiated[0]["headers"]["Link"].startswith(canonical))

    def test_index_md_and_missing_pages_in_markdown(self):
        files = self.routes.index({"handle": "filesystem"})
        index = [r for r in self.routes if "src" in r and re.search(r["src"], "/index.md") and "has" not in r]
        self.assertIn("/index.html.md", [r.get("dest") for r in index])
        self.assertIn('rel="canonical"', index[0]["headers"]["Link"])
        self.assertTrue(all(r["status"] == 404 for r in self.routes[files + 1:]))
        self.assertEqual([r["dest"] for r in self.routes[files + 1:]], ["/404.md", "/404.md", "/404.html"])
        self.assertIn("llms.txt", (self.out / "static" / "404.md").read_text(encoding="utf-8"))

    def test_markdown_only_when_asked_and_before_the_files(self):
        rewrites = [r for r in self.routes if r.get("dest", "").endswith(".html.md") and "has" in r]
        self.assertEqual(len(rewrites), 2)
        self.assertTrue(all(r["has"] == [vo.PEDE_MARKDOWN] for r in rewrites))
        self.assertEqual(sum(r.get("dest") == "/index.html.md" for r in self.routes), 2)
        files = self.routes.index({"handle": "filesystem"})
        self.assertTrue(all(self.routes.index(r) < files for r in rewrites))

    def test_headers_are_ascii_and_files_are_copied(self):
        for r in self.routes:
            for value in r.get("headers", {}).values():
                value.encode("ascii")
        self.assertTrue((self.out / "static" / "sumário.html").is_file())


if __name__ == "__main__":
    unittest.main()
