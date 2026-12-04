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
        self.assertNotIn("ld+json", out)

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
        xml = pp.sitemap_xml(["index.html", "sumário-executivo.html"], "2026-12-04")
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [e.text for e in ET.fromstring(xml).findall("s:url/s:loc", ns)]
        self.assertEqual(locs, [pp.BASE_URL, pp.BASE_URL + "sum%C3%A1rio-executivo.html"])
        self.assertIn("<lastmod>2026-12-04</lastmod>", xml)


if __name__ == "__main__":
    unittest.main()
