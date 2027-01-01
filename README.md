# Mongolian Humanizer

Mongolian Humanizer бол хиймэл оюуны хэрэгсэлд зориулсан нэмэлт ур чадвар (skill) юм. Хиймэл оюуны бичсэн, эсвэл гадаад хэлнээс орчуулсан монгол текстийг уншихад нэг л эвгүй санагддаг. Үг нь зөв мөртлөө өгүүлбэр нь монгол биш. Ринчен гуайн хэлсэнчлэн "Үг нь монгол, өгүүлбэр нь орос байна." Энэ ур чадвар ийм текстийг монгол найруулга зүйн ёсоор засна. Мөн апп, вэбийн дэлгэцийн текст, хэрэглэгчийн гарын авлага, системийн баримтыг монголоор бичиж, англиас орчуулахад тусална. Claude Code, Codex, Cursor зэрэг SKILL.md уншдаг хэрэгсэлд ажиллана.

*English below.*

## Жишээ

### Орчуулга шиг мэдээ

> **Өмнө:** Өчигдөр сургууль дээр эцэг эхчүүдтэй уулзалт хийгдсэн. Уулзалтаар хүүхдүүдийн сурлагын асуудлууд хөндөгдсөн. Олон эцэг эхчүүд санал хэлсэн. Багш нар саналуудыг хүлээн авсан. Цаашид хамтын ажиллагааны сайжруулалт хийгдэх болно.
>
> **Дараа:** Өчигдөр сургууль дээр эцэг эхчүүдтэй уулзалт болсон. Уулзалтаар хүүхдүүдийн сурлагын асуудлыг хөндөж, олон эцэг эх санал хэлсэн бөгөөд багш нар саналыг нь хүлээн авсан. Цаашид хамтын ажиллагааг сайжруулах болно.

- "уулзалт хийгдсэн", "сайжруулалт хийгдэх" гэсэн нэр үг + хийгдэх хэллэгийн оронд жинхэнэ үйл үг: "уулзалт болсон", "сайжруулах".
- "олон эцэг эхчүүд", "саналуудыг": тоо, хэмжээ заасан үгийн ард олон тоо давхардаж байна.
- Дөрвөн өгүүлбэр дараалан "-сан"-аар төгсөж тасархай сонсогдож байна. Нөхцөл үйл үг, "бөгөөд"-оор холбов.
- Шинэ баримт, шинэ үйлдэгч нэмээгүй.

### Чатботын эсээ

Claude Sonnet-ийн бичсэн эсээнээс:

> **Өмнө:** Нөгөө талаас, хэт их ашиглах нь олон сөрөг үр дагавар авчирдаг. **Юуны өмнө,** унтах цаг багасч, сурлагын амжилт буурдаг. **Мөн** нийгмийн сүлжээнд бусадтай өөрийгөө харьцуулах нь өөртөө итгэх итгэлийг сулруулж, сэтгэл гутрал, түгшүүр үүсгэх эрсдэлтэй. **Үүнээс гадна** онлайн дээрх хэрүүл, дээрэлхэлт, тохиромжгүй агуулгад өртөх аюул ч бий.
>
> **Дараа:** Нөгөө талаас, хэт их ашиглах нь олон сөрөг үр дагавар авчирдаг. Унтах цаг багасч, сурлагын амжилт буурдаг. Нийгмийн сүлжээнд бусадтай өөрийгөө харьцуулах нь өөртөө итгэх итгэлийг сулруулж, сэтгэл гутрал, түгшүүр үүсгэх эрсдэлтэй бөгөөд онлайн дээрх хэрүүл, дээрэлхэлт, тохиромжгүй агуулгад өртөх аюул ч бий.

Дөрвөн өгүүлбэрийн гурав нь "Юуны өмнө", "Мөн", "Үүнээс гадна"-аар эхэлж байна. Монгол хүн ингэж бичдэггүй: бидний хэмжилтээр чатбот "Мөн"-ийг хүнээс 4.5 дахин, "Юуны өмнө"-г 9.5 дахин олон хэрэглэдэг. Утгатай үг нэг ч өөрчлөгдөөгүй.

Чатбот хүсэлт гаргагчид хандсан мөр ("Мэдээж. Иймэрхүү пост болно:", "Өөр хувилбар хэрэгтэй бол хэлээрэй") нэмбэл түүнийг хасна. Нэрийг нь дурдаагүй "мэргэжилтнүүд", "судлаачид"-ыг тэмдэглэж, эх сурвалжаа нэрлэхийг сануулна. Нэрийг нь өөрөө зохиож бичихгүй.

### Дэлгэцийн текст

| Өмнө | Дараа |
|---|---|
| Өөрчлөлтийг хадгалах үйлдэл амжилтгүй боллоо. | Өөрчлөлтийг хадгалж чадсангүй. |
| Та устгахдаа итгэлтэй байна уу? | Устгах уу? |
| Тестүүд ногоон гарсан | Тестээр шалгахад бүгд зөв гарлаа |
| Энэ купоныг аль хэдийн ашигласан байна. | Энэ купоныг ашигласан байна. |

Claude-ийн 2026 онд монголоор бичсэн 7,503 мессежийг 2020 оноос өмнөх монгол вэбийн 28.7 сая үгтэй харьцууллаа. Claude "аль хэдийн"-ийг 49 дахин, "хараахан"-ыг 32 дахин, "тул"-ыг 11 дахин олон хэрэглэдэг байна. Ийм үг, хэллэг бүрийн оронд юу гэж бичихийг [references/ai-output.md](references/ai-output.md)-д жагсаав.

## Зарчим

Монгол найруулга зүйг баримтална.

**Засна:**

| Юуг | Жишээ |
|---|---|
| Нэр үг + хийх | "уулзалт хийлээ" → "уулзлаа" |
| Давхар идэвхгүй хэв | "зохион байгуулагдахаар төлөвлөгдөж байна" → "зохион байгуулахаар төлөвлөж байна" |
| Тооны ард олон тоо | "олон номууд" → "олон ном" |
| Ижил төгсгөлтэй тасархай өгүүлбэрүүд | "Эцэг эхчүүд санал хэлсэн. Багш нар хүлээн авсан." → "Эцэг эхчүүд санал хэлсэн бөгөөд багш нар хүлээн авсан." |
| Чатботын хүсэлт гаргагчид хандсан мөр | "Мэдээж. Иймэрхүү пост болно:" → хасна |
| Өгүүлбэр бүрийн эхэнд "Мөн", "Иймд" | Ихэнхийг нь хасна |
| Үгчилсэн орчуулга | "хүлээгдэж буй төлбөр" → "ороогүй байгаа төлбөр" |

**Хөндөхгүй:**

- Хос үг, тогтсон хэллэг: "эрх үүрэг", "уул ус"
- "юм", "шүү", "билээ" зэрэг сул үг
- "Та", "хүсье" зэрэг хүндэтгэлийн хэллэг. Текстийг бүдүүлэг, хүйтэн болгохгүй.
- Сайн бичсэн текст. "Засвар шаардлагагүй" гээд орхино.

**Нэмэхгүй:** баримт, тоо, нэр, эх сурвалж, үзэл бодол. "[Нэр]" гэх мэт хоосон зайг бөглөхгүй.

## Суулгах

```bash
npx skills add Batsuren02/mongolian-humanizer --global
```

Claude Code plugin хэлбэрээр:

```
/plugin marketplace add Batsuren02/mongolian-humanizer
/plugin install mongolian-humanizer@mongolian-humanizer
```

## Хэрэглэх

`/mongolian-humanizer` гэж бичээд текстээ тавина, эсвэл "Энэ текстийг найруулж өгөөч" гэж хэлнэ. Дэлгэцийн текст, заавар бичүүлэх, англи текст орчуулуулах бол шууд хүснэ: "Энэ алдааны мессежүүдийг монголоор бичээд өг", "Үүнийг кассчинд зориулж монголоор орчуул".

Богино текст дээр засварласан хувилбар, дараа нь гурав хүртэл мөр тайлбар өгнө. Урт текст дээр, эсвэл яагаад зассаныг нь асуувал таван хэсэгтэй хариулна: Дүгнэлт, Засвар хийсэн зүйлс, Хэвээр үлдээсэн зүйлс, Засварласан хувилбар, Анхаарах.

## Хамтдаа сайжруулъя

Skill буруу засвар хийвэл, эсвэл орчуулга шиг санагдсан текст таарвал Issue нээж, аль хэсэг нь яагаад эвгүй байгааг бичээрэй. Дүрэм өөрчилсөн бол `python -m unittest discover -s tests` ажиллуулна уу.

---

## English

An agent skill that writes, translates into, and edits Mongolian (Khalkha, Cyrillic) by the rules of Mongolian grammar and stylistics, not English writing advice. "Shorter, plainer, cut the formulas" makes Mongolian blunt and rude.

- **Screen text, guides, system documents:** short native wording for buttons, errors, states and steps, with placeholders kept ([references/ui-text.md](references/ui-text.md), [references/documents.md](references/documents.md)).
- **English into Mongolian:** a structure-by-structure guide ([references/english-to-mongolian.md](references/english-to-mongolian.md)) and a compact grammar ([references/grammar.md](references/grammar.md)).
- **Translated text:** turns noun-heavy calques back into verbs, removes redundant plurals, joins choppy runs of identical endings.
- **Chatbot output:** removes lines addressed to the requester, keeps template placeholders, eases piled-up "Мөн"/"Иймд", flags generic voice and unnamed experts, and replaces about 30 stock phrases that Claude repeats in work texts and native writers almost never use (measured, January 2027).
- **Never:** makes a text ruder or lower in register, or adds facts, sources, examples, or opinions.

Rules and evidence: [SKILL.md](SKILL.md), [references/ai-output.md](references/ai-output.md), [references/sources.md](references/sources.md).

**Scripts** (optional, stdlib Python): `scripts/mn_markers.py` reports style hits, overused words with a native replacement, and Latin letters inside Cyrillic words (`--register ui` for screen text); `scripts/mn_compare.py ORIGINAL REWRITE` checks a rewrite for register drops, changed numbers, lost placeholders, and blunt shortening.

**Evals:** 44 cases in `tests/eval/cases.jsonl` with a deterministic scorer (`tests/eval/check_outputs.py`), and the same cases in `evals/` for `claude plugin eval . --judge-model sonnet`.

### Changelog

- **0.4.0**: the skill now also writes and translates, not only edits. New guides for screen text, manuals and system documents, English to Mongolian, and a compact grammar. Claude's overused words measured against 28.7 million words of native text, with native replacements (ai-output.md A0, scripts/mn_stock.py). Checks for placeholders and for Latin letters inside Cyrillic words. Short answers by default. 8 new eval cases.
- **0.3.0**: measured rebuild. Chatbot-output tells from a corpus comparison (references/ai-output.md); rules that fired on most human texts narrowed; mn_markers.py recalibrated; mn_compare.py, a 36-case eval suite, and CI checks added; SKILL.md cut to the essentials, details in references/.
- **0.2.1**: resolved rule conflicts, fixed examples that changed meaning, rewrote this README in Mongolian.
- **0.2.0**: rebuilt on Mongolian stylistics.
- **0.1.0**: first version, adapted from English humanizer rules.

Structure and the no-fabrication rule follow [blader/humanizer](https://github.com/blader/humanizer). License: MIT.
