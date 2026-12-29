"""python -m unittest discover tests"""
import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree

SKILL = Path(__file__).parent.parent / "skills" / "job-search"
sys.path.insert(0, str(SKILL / "scripts"))
import cvdoc  # noqa: E402

CV = """# Ada Obi
Lagos, Nigeria | ada@example.com | [linkedin.com/in/adaobi](https://linkedin.com/in/adaobi?a=1&b=2)

## Experience
### Accountant | Mar 2022 - present
Harbour Foods, Lagos
- Closes accounts for 3 branches & cut the close from 9 days to 4 <really>.
- Moved payroll to **Sage** in 2023.

## Skills
**Accounting:** IFRS, payroll
"""
RECORD = "Ada Obi, Lagos, Nigeria, ada@example.com linkedin.com/in/adaobi\nAccountant at Harbour Foods, Mar 2022 to present. 3 branches. Close went from 9 days to 4. IFRS, payroll, Accounting."
NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


class Build(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "cv.docx"

    def tearDown(self):
        self.dir.cleanup()

    def test_text_is_complete_and_in_order(self):
        cvdoc.build(CV, self.path)
        with zipfile.ZipFile(self.path) as z:
            for name in z.namelist():
                ElementTree.fromstring(z.read(name))  # each part is well-formed
            root = ElementTree.fromstring(z.read("word/document.xml"))
        lines = ["".join("\t" if n.tag == NS + "tab" else n.text or "" for n in p.iter() if n.tag in (NS + "t", NS + "tab")) for p in root.iter(NS + "p")]
        expected = [cvdoc.plain(t).replace(" | ", "\t") if k == "entry" else cvdoc.plain(t) for k, t in cvdoc.parse(CV)]
        self.assertEqual(lines, expected)
        self.assertFalse(list(root.iter(NS + "tbl")))

    def test_needs_a_name(self):
        with self.assertRaises(ValueError):
            cvdoc.build("## Experience\n", self.path)


class Check(unittest.TestCase):
    def found(self, *args):
        return dict(cvdoc.check(*args))

    def test_reports_what_the_record_lacks(self):
        found = self.found(CV, RECORD)
        self.assertEqual(found["Names and tools that the record does not contain"], ["Sage"])
        self.assertEqual([x.split("<- ")[1] for x in found["Numbers that the record does not contain"]], ["2023"])

    def test_clean(self):
        self.assertEqual(self.found(CV.replace("- Moved payroll to **Sage** in 2023.\n", ""), RECORD), {})

    def test_a_number_from_the_posting_is_not_the_persons_own(self):
        self.assertIn("Numbers that the record does not contain", self.found("# Ada Obi\nI ran 40 sites.", "Ada Obi", "We have 40 sites"))

    def test_a_true_letter_is_clean(self):
        letter = "# Ada Obi\nLagos, Nigeria\n\n29 December 2026\n\nDear Hiring Manager,\n\nAt Harbour Foods I cut the close to 4 days, and I'm proud of it.\n\nYours faithfully,\n\nAda Obi\n"
        self.assertEqual(self.found(letter, RECORD), {})

    def test_a_month_may_be_shortened(self):
        self.assertEqual(self.found("# Ada Obi\nHere since March 2022.", "Ada Obi, Mar 2022"), {})
        self.assertIn("Names and tools that the record does not contain", self.found("# Ada Obi\nHere since June 2022.", "Ada Obi, Mar 2022"))

    def test_scaffold_and_hollow(self):
        found = self.found(CV + "- Results-driven, cut costs by X% at [Company]\n")
        self.assertEqual(found["Left to fill in"], ["X%", "[Company]"])
        self.assertEqual(found["Phrases that anyone could write"], ["results-driven"])


class Format(unittest.TestCase):
    def test_follows_the_agent_skills_specification(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        front = text.split("---")[1]
        fields = dict(re.findall(r"^([a-z-]+): ?(.*)$", front, re.M))
        self.assertEqual(fields["name"], SKILL.name)
        self.assertLessEqual(len(fields["description"]), 1024)
        self.assertLessEqual(len(fields["compatibility"]), 500)
        self.assertNotIn(": ", fields["description"])  # would need quotes in YAML
        self.assertNotIn(": ", fields["compatibility"])
        self.assertLessEqual(set(fields), {"name", "description", "license", "compatibility", "metadata", "allowed-tools"})
        self.assertLess(len(text.splitlines()), 500)

    def test_links_lead_somewhere(self):
        for page in SKILL.rglob("*.md"):
            for target in re.findall(r"\]\((?!https?:|mailto:)([^)]+)\)", page.read_text(encoding="utf-8")):
                self.assertTrue((page.parent / target).exists(), f"{page.name}: {target}")


if __name__ == "__main__":
    unittest.main()
