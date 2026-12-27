import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LUA = ROOT / "site" / "section-actions.lua"
REVISORES = ROOT / "site" / "revisores.json"


@unittest.skipUnless(shutil.which("pandoc"), "pandoc não instalado")
class SectionActionsTest(unittest.TestCase):
    def render(self, md, sectionmap, revisores=None, procura=None):
        meta = Path(tempfile.mkdtemp()) / "meta.json"
        dados = {"repo": "dono/repo", "sectionmap": sectionmap}
        if revisores is not None:
            dados["revisores"] = revisores
        if procura is not None:
            dados["procura"] = procura
        meta.write_text(json.dumps(dados), encoding="utf-8")
        return subprocess.run(
            ["pandoc", "--from", "markdown", "--to", "html", "--lua-filter", str(LUA), "--metadata-file", str(meta)],
            input=md, capture_output=True, text=True, check=True,
        ).stdout

    def test_links_are_added_under_the_heading(self):
        html = self.render("## Riscos {#riscos}\n\ntexto\n", {"riscos": "chapters/02-ciencia.md"})
        self.assertIn('class="section-actions"', html)
        self.assertIn('href="#riscos"', html)
        for template in ("corrigir-erro-ou-fonte.yml", "propor-alteracao.yml", "contestar-argumento.yml"):
            self.assertIn(f"https://github.com/dono/repo/issues/new?template={template}&section=riscos", html)
        self.assertIn("https://github.com/dono/repo/edit/main/chapters/02-ciencia.md", html)

    def test_ids_with_accents_and_dots_are_percent_encoded(self):
        html = self.render(
            "## Estratégia {#5.5-estratégia-de-negociação}\n",
            {"5.5-estratégia-de-negociação": "chapters/10-politica.md"},
        )
        encoded = "5.5-estrat%C3%A9gia-de-negocia%C3%A7%C3%A3o"
        for template in ("corrigir-erro-ou-fonte.yml", "propor-alteracao.yml", "contestar-argumento.yml"):
            self.assertIn(f"template={template}&section={encoded}", html)
        self.assertNotIn("section=5.5-estratégia", html)

    def test_level4_and_headings_without_map_entry_get_no_edit_link(self):
        html = self.render("#### Detalhe {#detalhe}\n\n## Sem mapa {#sem-mapa}\n", {})
        self.assertNotIn("section-actions", html.split("Sem mapa")[0])
        self.assertIn("section=sem-mapa", html)
        self.assertNotIn("/edit/main/", html)

    def test_chapter_without_reviewers_says_nobody_yet(self):
        html = self.render("# Ciência {#ciência}\n\n## Riscos {#riscos}\n", {}, {"ciência": []})
        self.assertEqual(html.count('class="revisto"'), 1)
        self.assertIn('Revisto por: <a href="contribuir.html#rever">ninguém ainda</a>', html)
        self.assertLess(html.index('class="revisto"'), html.index("Riscos"))

    def test_chapter_with_reviewers_shows_their_names_escaped(self):
        # O pandoc lê os nomes como Markdown: o HTML solto cai e o «&» sai escapado.
        html = self.render("# Ciência {#ciência}\n", {}, {"ciência": ["Ana Silva (FMUP)", "B & C <script>"]})
        self.assertIn("Revisto por: Ana Silva (FMUP); B &amp; C </p>", html)
        self.assertNotIn("<script>", html)
        self.assertNotIn("ninguém ainda", html)

    def test_chapter_without_reviewers_says_who_is_wanted(self):
        html = self.render("# Cânhamo {#cânhamo}\n", {}, {"cânhamo": []}, {"cânhamo": "quem cultive cânhamo & linho <script>"})
        self.assertIn(
            'Revisto por: <a href="contribuir.html#rever">ninguém ainda</a>. '
            "Procura-se: quem cultive cânhamo &amp; linho .</p>", html)
        self.assertNotIn("<script>", html)

    def test_wanted_profile_goes_away_once_someone_reviewed(self):
        html = self.render("# Cânhamo {#cânhamo}\n", {}, {"cânhamo": ["Ana Silva"]}, {"cânhamo": "quem cultive cânhamo"})
        self.assertIn("Revisto por: Ana Silva</p>", html)
        self.assertNotIn("Procura-se", html)

    def test_wanted_profile_alone_adds_no_line(self):
        self.assertNotIn("Procura-se", self.render("# Cânhamo {#cânhamo}\n", {}, None, {"cânhamo": "quem cultive cânhamo"}))

    def test_no_reviewer_line_outside_the_listed_chapters(self):
        html = self.render("# Parte I {#parte-i}\n\n## Riscos {#riscos}\n", {}, {"riscos": [], "outro": []})
        self.assertNotIn("revisto", html)
        self.assertNotIn("revisto", self.render("# Ciência {#ciência}\n", {}))


class ReviewersFileTest(unittest.TestCase):
    def test_lists_every_chapter_except_part_dividers_and_references(self):
        revisores = json.loads(REVISORES.read_text(encoding="utf-8"))["revisores"]
        for nomes in revisores.values():
            self.assertIsInstance(nomes, list)
        titulos = [
            linha.rsplit("{#", 1)[1].rstrip("} \n")
            for ficheiro in sorted((ROOT / "chapters").glob("*.md"))
            for linha in ficheiro.read_text(encoding="utf-8").splitlines()
            if linha.startswith("# ") and "{#" in linha
        ]
        esperados = [t for t in titulos if not t.startswith("parte-") and t != "referências"]
        self.assertEqual(sorted(revisores), sorted(esperados))

    def test_every_chapter_says_who_is_wanted(self):
        dados = json.loads(REVISORES.read_text(encoding="utf-8"))
        self.assertEqual(sorted(dados["procura"]), sorted(dados["revisores"]))
        for perfil in dados["procura"].values():
            self.assertIsInstance(perfil, str)
            self.assertTrue(perfil.strip())
            self.assertFalse(perfil.endswith("."))


if __name__ == "__main__":
    unittest.main()
