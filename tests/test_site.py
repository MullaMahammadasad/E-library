import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
HTML_PAGES = sorted(ROOT.glob("*.html"))


class PageReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        for attribute in ("href", "src"):
            value = attributes.get(attribute)
            if value:
                self.references.append((attribute, value))


def parse_page(path):
    parser = PageReferences()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


class StaticSiteTests(unittest.TestCase):
    def test_project_pages_exist(self):
        expected_pages = {
            "index.html",
            "products.html",
            "About.html",
            "login.html",
            "Register.html",
        }
        self.assertTrue(expected_pages.issubset({path.name for path in HTML_PAGES}))

    def test_local_references_resolve(self):
        missing = []

        for page in HTML_PAGES:
            for attribute, value in parse_page(page).references:
                target = urlsplit(value)
                if target.scheme or target.netloc:
                    continue

                relative_path = unquote(target.path)
                if relative_path.startswith("/"):
                    resolved = ROOT / relative_path.lstrip("/")
                elif relative_path:
                    resolved = page.parent / relative_path
                else:
                    resolved = page

                if not resolved.is_file():
                    missing.append(f"{page.relative_to(ROOT)}: {attribute}={value}")

        self.assertEqual([], missing, "Missing local references:\n" + "\n".join(missing))

    def test_local_fragments_resolve(self):
        missing = []

        for page in HTML_PAGES:
            for attribute, value in parse_page(page).references:
                if attribute != "href":
                    continue
                target = urlsplit(value)
                if not target.fragment or target.scheme or target.netloc:
                    continue

                relative_path = unquote(target.path)
                if relative_path.startswith("/"):
                    target_page = ROOT / relative_path.lstrip("/")
                elif relative_path:
                    target_page = page.parent / relative_path
                else:
                    target_page = page

                if target_page.suffix.lower() != ".html" or not target_page.is_file():
                    continue
                if unquote(target.fragment) not in parse_page(target_page).ids:
                    missing.append(f"{page.relative_to(ROOT)}: href={value}")

        self.assertEqual([], missing, "Missing local anchors:\n" + "\n".join(missing))


if __name__ == "__main__":
    unittest.main()
