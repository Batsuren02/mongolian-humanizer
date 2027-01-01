import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import mn_markers  # noqa: E402
import mn_stock  # noqa: E402

AI_OUTPUT = (ROOT / "references" / "ai-output.md").read_text(encoding="utf-8")
UI_TEXT = (ROOT / "references" / "ui-text.md").read_text(encoding="utf-8")


def labels(found: list[str]) -> list[str]:
    return [f.split(" ×")[0].split(" → ")[0] for f in found]


class StockPhrasesTest(unittest.TestCase):
    def test_flags_literal_software_talk(self):
        found = labels(mn_stock.check_stock_phrases("Хүлээгдэж буй төлбөр гурав байна. Бүх тест ногоон гарсан."))
        self.assertEqual(found, ["хүлээгдэж буй", "тест ногоон"])

    def test_each_hit_carries_a_native_replacement(self):
        for hit in mn_stock.check_stock_phrases("Систем алдаа өгсөн. Захиалга үүсгэх амжилтгүй боллоо."):
            self.assertIn(" → ", hit)

    def test_plain_native_sentences_are_clean(self):
        for text in (
            "Өнгөрсөн зун аав ээжтэйгээ хөдөө явж, нутгийнхаа уул усыг тойрч ирлээ.",
            "Дэлгэцэд алдаа заавал касс руу утсаар хэлээрэй.",
            "Археологчид шинэ булшнаас хүрэл зэвсэг олжээ.",
            "Ногоон байгууламжийг нэмэгдүүлэх ажил эхэллээ.",
        ):
            with self.subTest(text):
                self.assertEqual(mn_stock.check_stock_phrases(text), [])

    def test_inflected_forms_are_found(self):
        self.assertEqual(labels(mn_stock.check_stock_phrases("Гурван олдворыг засаад хоёр цоорхойг нөхлөө.")),
                         ["олдвор", "цоорхой"])


class OverusedWordsTest(unittest.TestCase):
    def test_one_use_is_fine(self):
        self.assertEqual(mn_stock.check_overused("Тайлан аль хэдийн гарсан. Одоо илгээнэ."), [])

    def test_repeats_in_a_short_text_are_flagged(self):
        text = "Тайлан аль хэдийн гарсан. Захиалга аль хэдийн ирсэн. Бараа хэвээр байна."
        self.assertEqual(labels(mn_stock.check_overused(text)), ["аль хэдийн"])

    def test_long_text_with_the_same_count_is_not_flagged(self):
        text = "Тайлан аль хэдийн гарсан. " + "Бид өглөө эрт гараад уул руу явж хоол идсэн. " * 60 + "Ном аль хэдийн ирсэн."
        self.assertEqual(mn_stock.check_overused(text), [])

    def test_tul_needs_three(self):
        two = "Бороо орсон тул явсангүй. Зам хаалттай тул хүлээв."
        self.assertEqual(mn_stock.check_overused(two), [])
        self.assertEqual(labels(mn_stock.check_overused(two + " Цаг оройтсон тул харьлаа.")), ["тул"])


class UiRegisterTest(unittest.TestCase):
    def test_ui_register_flags_dialog_calques(self):
        text = "Та барааг устгахдаа итгэлтэй байна уу?\nӨөрчлөлтийг амжилттай хадгаллаа.\nҮйлдлийг буцаах боломжгүй"
        found = labels(mn_markers.analyze(text, "ui")["flags"]["ui_calques"])
        self.assertEqual(found, ["итгэлтэй байна уу", "амжилттай …лаа", "-х боломжгүй"])

    def test_other_registers_do_not_run_ui_checks(self):
        self.assertNotIn("ui_calques", mn_markers.analyze("Үйлдлийг буцаах боломжгүй.", "essay")["flags"])

    def test_suffix_glued_to_a_placeholder(self):
        found = mn_markers.analyze("{count}-ын {total}\n{name} ажилтныг хаслаа", "ui")["flags"]["placeholder_suffix"]
        self.assertEqual(found, ["{count}-ын"])

    def test_generic_voice_is_muted_for_manuals(self):
        text = "Товч дарахад цонх нээгддэг. Тайлан өдөр бүр гардаг. Дүн доор харагддаг. Жагсаалт шинэчлэгддэг."
        self.assertNotIn("generic_voice", mn_markers.analyze(text, "manual")["flags"])


class ScriptMixupsTest(unittest.TestCase):
    def test_latin_letters_inside_a_cyrillic_word(self):
        self.assertEqual(mn_stock.check_script_mixups("Захиалга vгаагчид, Anхаарах, зөвхөn"),
                         ["vгаагчид", "Anхаарах", "зөвхөn"])

    def test_foreign_cyrillic_letters(self):
        self.assertEqual(mn_stock.check_script_mixups("Тѳлбѳр төлөх"), ["Тѳлбѳр"])

    def test_latin_name_with_a_mongolian_suffix_is_fine(self):
        self.assertEqual(mn_stock.check_script_mixups("Excelийн файл, POS-ын тайлан, iPhoneоор"), [])


class TableAndReferencesAgreeTest(unittest.TestCase):
    def test_stock_and_overused_labels_are_documented(self):
        for entry in mn_stock.STOCK + mn_stock.OVERUSED:
            with self.subTest(entry.label):
                self.assertIn(entry.label, AI_OUTPUT)

    def test_ui_labels_are_documented(self):
        for entry in mn_stock.UI_CALQUES:
            with self.subTest(entry.label):
                self.assertIn(entry.label, UI_TEXT)


if __name__ == "__main__":
    unittest.main()
