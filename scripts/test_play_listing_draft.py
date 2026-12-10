"""P2 source-only Play description checks; no device/Play approval is inferred."""
import json
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]

class AdaptivePlayDescriptionTests(unittest.TestCase):
    def test_listing_reference_no_false_release_authority(self):
        manifest=json.loads((ROOT/"release-kit/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["app"]["application_id"],"it.riccardopinato.adaptive_landscape")
        self.assertEqual(manifest["documents"]["store_listing"],"release-kit/PLAY_LISTING_DRAFT.md")
        self.assertIsNone(manifest["links"]["privacy_policy"])
        for gate in ("store_listing","privacy_public","privacy_in_app","data_safety","physical_qa","signed_release","play_console"):
            self.assertEqual(manifest["gates"][gate]["status"],"NOT_VERIFIED")
            self.assertEqual(manifest["gates"][gate]["evidence"],[])

    def test_bilingual_titles_and_short_descriptions(self):
        text=(ROOT/"release-kit/PLAY_LISTING_DRAFT.md").read_text(encoding="utf-8")
        self.assertIn("SOURCE_ONLY_STORE_LISTING_DRAFT",text)
        self.assertIn("NON APPROVATA",text)
        self.assertIn("WallpaperService",text)
        self.assertIn("manual",text.lower())
        for lang,title,short in (("Italiano","Titolo","Descrizione breve"),
                                 ("English","Title","Short description")):
            block=text.split("## "+lang+"\n",1)[1].split("\n## ",1)[0]
            m1=re.search(r"^- "+title+r": (.+)$",block,re.MULTILINE)
            m2=re.search(r"^- "+short+r": (.+)$",block,re.MULTILINE)
            self.assertIsNotNone(m1)
            self.assertIsNotNone(m2)
            self.assertLessEqual(len(m1.group(1)),30)
            self.assertLessEqual(len(m2.group(1)),80)
            self.assertGreater(len(block),300)

if __name__=="__main__":
    unittest.main()
