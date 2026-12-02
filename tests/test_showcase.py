"""Checks for the showcase repository: no broken local links, valid images, no private data."""

import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]

# Markdown images/links and HTML src/href attributes.
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"")

ALLOWED_EMAILS = {"noreply@anthropic.com"}
PRIVATE_PATTERNS = {
    "local path": re.compile(r"(/home/[a-z]|/Users/[A-Za-z]|[A-Z]:\\\\Users)"),
    "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "API key": re.compile(r"(sk-[A-Za-z0-9_-]{20,}|gsk_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,})"),
    "e-mail": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "employer name": re.compile(r"\bdell\b", re.IGNORECASE),
}
TEXT_SUFFIXES = {".md", ".svg", ".yml", ".yaml", ".py", ".txt", ""}


def tracked_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True)
    return [ROOT / line for line in out.stdout.splitlines() if line]


def local_targets(readme):
    for match in LINK_RE.finditer(readme.read_text(encoding="utf-8")):
        target = match.group(1) or match.group(2)
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        yield target.split("#")[0]


class ReadmeLinks(unittest.TestCase):
    def test_both_readmes_exist(self):
        for readme in READMES:
            self.assertTrue(readme.is_file(), readme.name)

    def test_local_targets_exist(self):
        for readme in READMES:
            for target in local_targets(readme):
                with self.subTest(readme=readme.name, target=target):
                    self.assertTrue((ROOT / target).exists(), f"{readme.name} links to missing {target}")

    def test_readmes_show_the_same_figures(self):
        def figures(readme):
            return {Path(t).name.replace(".fr.", ".") for t in local_targets(readme) if t.startswith("docs/")}

        self.assertEqual(figures(READMES[0]), figures(READMES[1]))

    def test_images_have_alt_text(self):
        for readme in READMES:
            text = readme.read_text(encoding="utf-8")
            with self.subTest(readme=readme.name):
                self.assertNotRegex(text, r"!\[\s*\]\(", "Markdown image without alt text")
                for tag in re.findall(r"<img [^>]*>", text):
                    self.assertRegex(tag, r'alt="[^"]+"', tag)


class Images(unittest.TestCase):
    def test_svgs_are_well_formed_and_titled(self):
        for svg in sorted(ROOT.glob("docs/*.svg")):
            with self.subTest(svg=svg.name):
                root = ET.parse(svg).getroot()
                self.assertTrue(root.tag.endswith("svg"))
                self.assertIn("viewBox", root.attrib)
                titles = [el for el in root.iter() if el.tag.endswith("title")]
                self.assertTrue(titles, "SVG without <title> for screen readers")

    def test_raster_images_have_valid_headers(self):
        signatures = {".png": b"\x89PNG\r\n\x1a\n", ".gif": b"GIF89a"}
        for path in sorted(ROOT.glob("docs/*")):
            if path.suffix in signatures:
                with self.subTest(image=path.name):
                    self.assertEqual(path.read_bytes()[:8][: len(signatures[path.suffix])], signatures[path.suffix])
                    self.assertLess(path.stat().st_size, 1_000_000, "keep images under 1 MB")


class PrivateData(unittest.TestCase):
    def test_no_private_data_in_tracked_text(self):
        for path in tracked_files():
            if path.suffix not in TEXT_SUFFIXES or path.parent.name == "tests" or path.name.startswith("audit-"):
                continue
            text = path.read_text(encoding="utf-8")
            for label, pattern in PRIVATE_PATTERNS.items():
                for found in pattern.findall(text):
                    found = found if isinstance(found, str) else found[0]
                    if label == "e-mail" and found in ALLOWED_EMAILS:
                        continue
                    with self.subTest(file=path.name, kind=label):
                        self.fail(f"{label} in {path.relative_to(ROOT)}: {found}")

    def test_no_local_agent_settings_published(self):
        self.assertFalse(any(".claude" in p.parts for p in tracked_files()))


if __name__ == "__main__":
    unittest.main()
