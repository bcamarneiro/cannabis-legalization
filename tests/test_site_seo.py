import importlib.util
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "postprocess", Path(__file__).resolve().parent.parent / "site" / "postprocess.py")
pp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pp)

PAGE = """<html><head><title>CAPÍTULO</title>
<meta name="description" content="geral" />
<!--SEO-->
</head><body><main id="content"><h1 id="x">T</h1>
<p class="section-actions"><a>Ligação</a></p>
<p>curto</p>
<blockquote><p><strong>TL;DR (30 segundos):</strong> %s &amp; mais.</p></blockquote>
</main></body></html>"""


class DescriptionTest(unittest.TestCase):
    def test_skips_actions_and_short_paragraphs_and_strips_tags(self):
        d = pp.description_from(PAGE % "Portugal exportou muita cannabis", "fb")
        self.assertEqual(d, "Portugal exportou muita cannabis & mais.")

    def test_cuts_on_a_word_boundary_with_ellipsis(self):
        d = pp.description_from(PAGE % ("palavra " * 60), "fb", limit=155)
        self.assertLessEqual(len(d), 156)
        self.assertTrue(d.endswith("palavra…"))

    def test_fallback_when_no_paragraph(self):
        self.assertEqual(pp.description_from("<main><h1>x</h1></main>", "fb"), "fb")


class UrlTest(unittest.TestCase):
    def test_canonical_is_absolute_and_percent_encoded(self):
        self.assertEqual(pp.page_url("sumário-executivo.html"),
                         pp.BASE_URL + "sum%C3%A1rio-executivo.html")
        self.assertEqual(pp.page_url("index.html"), pp.BASE_URL)

    def test_add_seo_sets_title_description_canonical_og(self):
        out = pp.add_seo("sumário-executivo.html", PAGE % "Portugal exportou muita cannabis", "fb")
        self.assertIn("<title>CAPÍTULO – Regulação da Cannabis em Portugal</title>", out)
        self.assertEqual(out.count('name="description"'), 1)
        self.assertIn('<link rel="canonical" href="' + pp.BASE_URL + 'sum%C3%A1rio-executivo.html">', out)
        for tag in ('og:type" content="article"', 'og:locale" content="pt_PT"', "og-image.png",
                    'twitter:card" content="summary_large_image"'):
            self.assertIn(tag, out)
        self.assertNotIn("<!--SEO-->", out)
        blocks = [json.loads(b.split("</script>")[0])
                  for b in out.split('<script type="application/ld+json">')[1:]]
        self.assertEqual([b["@type"] for b in blocks], ["Article", "BreadcrumbList"])
        self.assertEqual(blocks[0]["headline"], "CAPÍTULO")
        self.assertNotIn("dateModified", blocks[0])

    def test_not_found_has_no_jsonld_and_no_robots(self):
        out = pp.add_seo("404.html", PAGE % "Portugal exportou muita cannabis", "fb")
        self.assertNotIn("ld+json", out)
        self.assertNotIn('name="robots"', out)

    def test_home_toc_keeps_link_outside_the_button(self):
        nav = ('<nav id="TOC"><h2 id="indice">Índice</h2><ul><li><a href="a.html"><span '
               'class="toc-section-number">1</span> Cap &amp; A</a><ul><li><a href="a.html#b">B</a></li></ul></li></ul></nav>')
        out = pp.home_toc(nav, pp.toc_items(nav))
        self.assertIn('</a><details><summary aria-label="Subcapítulos de Cap &amp; A"></summary>', out)

    def test_home_toc_has_descriptions_and_part_headings(self):
        nav = ('<nav id="TOC"><h2 id="indice">Índice</h2><ul><li><a href="parte-i.html">Parte I</a></li>'
               '<li><a href="a.html">A</a></li></ul></nav>')
        out = pp.home_toc(nav, pp.toc_items(nav), {"a.html": ["A", "Uma & outra"]})
        self.assertIn('<section id="TOC" aria-labelledby="indice">', out)
        self.assertIn('<h3><a href="parte-i.html">Parte I</a></h3>', out)
        self.assertIn('A</a><p>Uma &amp; outra</p>', out)
        self.assertNotIn("nav", out)

    def test_home_has_jsonld_and_keeps_title(self):
        out = pp.add_seo("index.html", PAGE.replace("CAPÍTULO", "Regulação da Cannabis em Portugal"), "fb")
        self.assertIn("<title>Regulação da Cannabis em Portugal</title>", out)
        self.assertIn('og:type" content="website"', out)
        ld = out.split('<script type="application/ld+json">')[1].split("</script>")[0]
        data = json.loads(ld)
        self.assertEqual(data["inLanguage"], "pt-PT")
        self.assertEqual(data["author"]["name"], "Bruno Camarneiro")
        self.assertIn("by-sa/4.0", data["license"])


class SitemapTest(unittest.TestCase):
    def test_sitemap_is_valid_xml_with_encoded_urls(self):
        xml = pp.sitemap_xml(["index.html", "sumário-executivo.html"], {"index.html": "2026-12-04"})
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [e.text for e in ET.fromstring(xml).findall("s:url/s:loc", ns)]
        self.assertEqual(locs, [pp.BASE_URL, pp.BASE_URL + "sum%C3%A1rio-executivo.html"])
        self.assertEqual(xml.count("<lastmod>2026-12-04</lastmod>"), 1)


if __name__ == "__main__":
    unittest.main()
