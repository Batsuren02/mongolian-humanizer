from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mn_text import CYR  # noqa: E402

START = rf"(?<![{CYR}])"
END = rf"(?![{CYR}])"
FOREIGN_CYRILLIC = "ѲѳѴѵЇїЄєІіҰұҚқҢңҺһ"
LATIN_SUFFIXES = (
    "ийн|ын|гийн|ний|ны|ы|н|ийг|ыг|г|д|т|ад|эд|од|өд|аас|ээс|оос|өөс|аар|ээр|оор|өөр|"
    "тай|тэй|той|руу|рүү|луу|лүү|ууд|үүд|аа|ээ|оо|өө|гүй|ч|л"
)


class Entry(NamedTuple):
    label: str
    pattern: str
    native: str


class Overused(NamedTuple):
    label: str
    pattern: str
    native: str
    min_count: int
    min_per_1000: float


STOCK: tuple[Entry, ...] = (
    Entry("хүлээгдэж буй", START + "хүлээгдэж буй", "хүлээж байгаа; батлаагүй, дуусаагүй, шийдэгдээгүй"),
    Entry("зан төлөв", START + "зан төлөв", "ажиллагаа; яаж ажилладаг нь"),
    Entry("анхдагчаар", START + "анхдагчаар", "анхнаасаа; өөрчлөхгүй бол"),
    Entry("алдаа өгөх", START + "алдаа өг(?:ч|нө|дөг|сөн|лөө|өх|өв|вөл)", "алдаа заах, алдаа гарах"),
    Entry("амжилтгүй болох", START + "амжилтгүй бол", "-ж чадсангүй; -сангүй; болсонгүй"),
    Entry("хэвээр үлдэх", START + "хэвээр(?:ээ)? үлд", "хэвээрээ байна; өөрчлөгдөхгүй; дуусаагүй байна"),
    Entry("олдвор", START + "олдвор", "илэрсэн алдаа, асуудал; олж мэдсэн зүйл"),
    Entry("цоорхой", START + "цоорхой", "дутуу зүйл, дутагдал; орхигдсон"),
    Entry("нотолгоо", START + "нотолгоо", "нотлох баримт; баримт"),
    Entry(
        "тест ногоон",
        START + rf"(?:тест|шалгалт)[{CYR}]* (?:бүгд )?(?:ногоон|улаан)|(?:ногоон|улаан) гар(?:сан|лаа|ав|на)",
        "тестээр шалгахад бүгд зөв гарлаа; алдаа гарлаа",
    ),
    Entry("нээлттэй асуулт", START + "нээлттэй асуу", "шийдээгүй асуудал; тодорхой болоогүй зүйл"),
    Entry("таны шийдвэр", START + "таны шийдвэр", "та аль нь болохыг хэлээрэй"),
    Entry("та шийднэ", START + "та шийднэ", "та өөрөө сонгоорой"),
    Entry("зөвхөн унших", START + "зөвхөн унших", "зөвхөн харна, засахгүй"),
    Entry("хөндөөгүй", START + "хөндө(?:өгүй|хгүй)", "өөрчлөөгүй, засаагүй; өөрчлөхгүй"),
    Entry("чимээгүй өнгөрөх", START + "чимээгүй(?:хэн)? (?:өнгөр|унта|алга|орхи|ал)", "алдаа заалгүй; мэдэгдэлгүй"),
    Entry("заавал биш", START + "заавал биш", "бичихгүй байж болно; албагүй"),
    Entry("захын тохиолдол", START + "захын тохиолдол", "ховор тохиолдол"),
    Entry("хүрээнээс гадуур", START + "хүрээнээс гадуур", "энд хамаарахгүй"),
    Entry("ажиллуулалт", START + "(?:ажиллуулалт|батлалт|ачаалалт)", "үйл үгээр: ажиллуулах, батлах, ачаалах"),
)

OVERUSED: tuple[Overused, ...] = (
    Overused("аль хэдийн", START + "аль хэдийн" + END, "-чихсан; -сан байна; эсвэл хасах", 2, 5),
    Overused("хараахан", START + "хараахан" + END, "одоогоор …-аагүй; одоо болтол …-аагүй", 2, 5),
    Overused("хэвээр", START + "хэвээр" + END, "хэвээрээ; өөрчлөгдөөгүй; эсвэл хасах", 2, 5),
    Overused("автоматаар", START + "автоматаар" + END, "систем …-на; хэрэгтэй газар нь нэг удаа", 2, 5),
    Overused("тусдаа", START + "(?:тусдаа|тусад нь)" + END, "өөр, салангид; эсвэл хасах", 2, 5),
    Overused("бүрд", START + "бүрд" + END, "бүрт, болгонд", 2, 5),
    Overused("-магц", rf"{START}[{CYR}]+м[аэоө]гц{END}", "-хад, -нгуут, -аад", 2, 5),
    Overused("тул", START + "тул" + END, "учраас, болохоор; -аад, -ж", 3, 10),
    Overused("зөвхөн", START + "зөвхөн" + END, "сул үг л: менежер л батална", 3, 10),
)

UI_CALQUES: tuple[Entry, ...] = (
    Entry("итгэлтэй байна уу", "итгэлтэй байна уу", "…-х уу?"),
    Entry("амжилттай …лаа", START + rf"амжилттай [{CYR}]+(?:лаа|лээ|лоо|лөө|сан|сэн|сон|сөн){END}", "хадгаллаа, илгээлээ"),
    Entry("-х боломжгүй", rf"{START}[{CYR}]+х боломжгүй", "-ж болохгүй; -ж чадахгүй"),
    Entry("хүлээгдэж байна", START + "хүлээгдэж байна", "хүлээж байна; батлаагүй; илгээгээгүй"),
    Entry("сонголт хийнэ үү", START + "сонголт(?:оо)? хийнэ", "юуг сонгохыг нэрлэ: бараагаа сонгоно уу"),
    Entry("хүлээх хугацаа", START + "хүлээх хугацаа (?:дуус|хэтэр)", "хариу ирсэнгүй"),
    Entry("аль хэдийн", START + "аль хэдийн" + END, "хасах: ашигласан байна"),
    Entry("хараахан", START + "хараахан" + END, "одоогоор …-аагүй байна"),
    Entry("автоматаар", START + "автоматаар" + END, "ойлгомжтой бол хасах; хэрэгтэй бол нэг удаа"),
    Entry("хийгдлээ", START + "хийгд(?:лээ|сэн|эж)", "үйл үгээр: хадгаллаа"),
)

PLACEHOLDER_SUFFIX = re.compile(rf"(?:\{{[^{{}}\n]*\}}|%(?:\(\w+\))?[sd])-?[{CYR}]+")
MIXED_WORD = re.compile(rf"(?<![{CYR}A-Za-z])[{CYR}A-Za-z]{{3,}}(?![{CYR}A-Za-z])")
LATIN_WITH_SUFFIX = re.compile(rf"[A-Za-z]{{2,}}(?:{LATIN_SUFFIXES})")
FOREIGN_LETTER_WORD = re.compile(rf"[{CYR}{FOREIGN_CYRILLIC}]*[{FOREIGN_CYRILLIC}][{CYR}{FOREIGN_CYRILLIC}]*")
CYR_LETTER = re.compile(rf"[{CYR}]")
LATIN_LETTER = re.compile(r"[A-Za-z]")
WORDS = re.compile(rf"[{CYR}A-Za-z]+")


def _hits(text: str, entries: tuple[Entry, ...]) -> list[str]:
    found = []
    for entry in entries:
        count = len(re.findall(entry.pattern, text, re.IGNORECASE))
        if count:
            times = f" ×{count}" if count > 1 else ""
            found.append(f"{entry.label}{times} → {entry.native}")
    return found


def check_stock_phrases(text: str) -> list[str]:
    return _hits(text, STOCK)


def check_ui_calques(text: str) -> list[str]:
    return _hits(text, UI_CALQUES)


def check_overused(text: str) -> list[str]:
    total = max(len(WORDS.findall(text)), 1)
    found = []
    for entry in OVERUSED:
        count = len(re.findall(entry.pattern, text, re.IGNORECASE))
        if count >= entry.min_count and 1000 * count / total >= entry.min_per_1000:
            found.append(f"{entry.label} ×{count} → {entry.native}")
    return found


def check_placeholder_suffix(text: str) -> list[str]:
    return PLACEHOLDER_SUFFIX.findall(text)


def _is_mixed(word: str) -> bool:
    if not (CYR_LETTER.search(word) and LATIN_LETTER.search(word)):
        return False
    return not LATIN_WITH_SUFFIX.fullmatch(word)


def check_script_mixups(text: str) -> list[str]:
    mixed = [w for w in MIXED_WORD.findall(text) if _is_mixed(w)]
    return mixed + FOREIGN_LETTER_WORD.findall(text)
