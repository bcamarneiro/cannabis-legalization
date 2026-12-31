import importlib.util
import json
import re
import shutil
import subprocess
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

    def build_with_key(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        site, out = Path(tmp.name, "site"), Path(tmp.name, "out")
        site.mkdir()
        (site / "index.html").write_text('posthog.init("phc_teste", {', encoding="utf-8")
        (site / "sumário.html").write_text("x", encoding="utf-8")
        vo.main(site, out)
        return out, json.loads((out / "config.json").read_text(encoding="utf-8"))["routes"]

    def test_without_key_there_is_no_counter(self):
        self.assertFalse((self.out / "functions").exists())
        self.assertFalse(any("middlewarePath" in r for r in self.routes))

    def test_only_known_agents_reach_the_counter(self):
        out, routes = self.build_with_key()
        self.assertTrue((out / "functions" / "_middleware.func" / ".vc-config.json").is_file())
        self.assertEqual([i for i, r in enumerate(routes) if "middlewarePath" in r], [1])
        ua = re.compile(routes[1]["has"][0]["value"])
        for agent in ("Mozilla/5.0 (compatible; GPTBot/1.2)", "Mozilla/5.0 (compatible; bingbot/2.0)", "Claude-User/1.0"):
            self.assertTrue(ua.fullmatch(agent), agent)
        self.assertIsNone(ua.fullmatch("Mozilla/5.0 (Windows NT 10.0) Chrome/143.0 Safari/537.36"))
        for path, counted in (("/", True), ("/llms.txt", True), ("/index.html.md", True),
                              ("/site.css", False), ("/og-image.png", False)):
            self.assertEqual(bool(re.search(routes[1]["src"], path)), counted, path)

    @unittest.skipUnless(shutil.which("node"), "sem node")
    def test_counter_sends_only_the_allowed_fields(self):
        out, _ = self.build_with_key()
        js = (out / "functions" / "_middleware.func" / "index.js").read_text(encoding="utf-8")
        prova = """
const pedidos = [], tarefas = [];
const contexto = { waitUntil: (p) => tarefas.push(p) };
const envia = async (url, init) => { pedidos.push([url, JSON.parse(init.body)]); throw new Error("em baixo"); };
const pede = (url, ua) => conta(new Request(url, { headers: { "user-agent": ua } }), contexto, envia);
const r = pede("https://cannabisregulada.pt/sum%C3%A1rio.html?q=privado", "x (compatible; GPTBot/1.2)");
pede("https://cannabisregulada.pt/bruno@exemplo.pt", "Mozilla/5.0 (compatible; bingbot/2.0)");
pede("https://cannabisregulada.pt/%E0", "ClaudeBot/1.0");
pede("https://copia.vercel.app/", "GPTBot/1.2");
pede("https://cannabisregulada.pt/", "Mozilla/5.0 Chrome/143.0 Safari/537.36");
await Promise.all(tarefas);
console.log(JSON.stringify([r.headers.get("x-middleware-next"), pedidos]));
"""
        r = subprocess.run(["node", "--input-type=module", "-e", js + prova],
                           capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, 0, r.stderr)
        segue, pedidos = json.loads(r.stdout)
        self.assertEqual(segue, "1")
        self.assertEqual(pedidos[0], ["https://eu.i.posthog.com/capture/", {
            "api_key": "phc_teste", "event": "agent_visit", "properties": {
                "distinct_id": "agent:GPTBot", "agent": "GPTBot", "kind": "training",
                "page_type": "/sumário.html", "$host": "cannabisregulada.pt",
                "$process_person_profile": False, "$geoip_disable": True}}])
        self.assertEqual([(p["properties"]["agent"], p["properties"]["page_type"]) for _, p in pedidos[1:]],
                         [("Bingbot", "other"), ("ClaudeBot", "other")])

    def test_headers_are_ascii_and_files_are_copied(self):
        for r in self.routes:
            for value in r.get("headers", {}).values():
                value.encode("ascii")
        self.assertTrue((self.out / "static" / "sumário.html").is_file())


if __name__ == "__main__":
    unittest.main()
