---
name: mongolian-humanizer
description: |
  Write, translate, or edit Mongolian (Cyrillic) so it reads like a skilled
  Mongolian wrote it, by the rules of Mongolian grammar and stylistics
  (найруулга зүй), not English writing advice. Use for any Mongolian text a
  person will read: app and screen text (buttons, errors, labels), user
  guides, system documents, explanations for non-IT people, reports, letters,
  posts, essays; translating English into Mongolian (монгол руу орчуулах);
  and to proofread, polish, or humanize Mongolian (найруулах, засах,
  сайжруулах), or when it sounds translated, stiff, or AI-written (орчуулга
  шиг, робот шиг, ChatGPT шиг). Keeps facts, register, and politeness.
license: MIT
metadata:
  version: "0.4.0"
  based_on: https://github.com/blader/humanizer
---

# Mongolian Humanizer

Make Mongolian read as if a good Mongolian writer wrote it. English advice ("shorter, blunter, more direct") makes Mongolian rude; English sentences under Mongolian words make it sound like a robot.

> Өөрчлөлтийг хадгалах үйлдэл амжилтгүй боллоо. → Өөрчлөлтийг хадгалж чадсангүй.

## Pick the job

| Job | Start from | Read |
|---|---|---|
| **Edit** somebody's text | the text; change as little as it needs | [false-positives.md](references/false-positives.md), then the file for what you found |
| **Translate** into Mongolian | the meaning, not the sentence | [english-to-mongolian.md](references/english-to-mongolian.md) |
| **Screen text**: buttons, errors, labels | what the reader must do now | [ui-text.md](references/ui-text.md) |
| **Guide, system document, explaining an incident** | what the reader will do after reading | [documents.md](references/documents.md) |
| **Write** anything new | say it to one real reader | [grammar.md](references/grammar.md), [ai-output.md](references/ai-output.md) A0 |

Jobs combine: a translated user guide needs both files. Your own chat answers and summaries in Mongolian are "write" too.

## Principles

1. **The verb carries the sentence.** "Төслийн үр дүнгийн үнэлгээ хийгдсэн" → "Төслийн үр дүнг үнэлсэн".
2. **The sentence must be Mongolian, not just the words.** Rinchen: "Үг нь монгол, өгүүлбэр нь орос байна." Say the meaning aloud, then write that.
3. **Endings do the work of small words.** -сан байна already says "already", -аа says "your". Do not add a word for them.
4. **Join actions with converbs** (-ж, -аад, -вал, -хад). Do not chop text into short sentences, and do not hang every reason on "тул".
5. **Balance is a virtue.** Paired words (эрх үүрэг, ах дүү) and parallel clauses are not redundant.
6. **Endings and particles carry meaning.** Keep юм, билээ, шүү, "-даг юм".
7. **Plain words.** If a cashier would not say it, find what they would say.
8. **Respect.** Keep "Та", courtesy formulas, and softeners. Never make a text colder or ruder.

## Rules

1. **Never invent.** No new facts, names, numbers, sources, examples, or opinions. Never fill a placeholder ("[Нэр]"). If the source is unclear, ask or flag it; never turn "unknown" into "failed" or "done".
2. **Meaning and tone stay.** Same meaning, same or higher politeness. Casual only if the user asks.
3. **Already good? Change nothing,** and say so. Formal is not robotic. But when the user says a text sounds bad, translated, or AI-written, believe them and find why. A plain request to edit is not such a complaint.
4. **The author wins.** Keep their dialect, style, and script (Latin stays Latin). Explain in the user's language.
5. **Your own words are Mongolian.** Never bring in a Russian, English, or other foreign word, or an invented or clipped form of one, unless it is already established Mongolian and more common than the native word ([translationese.md](references/translationese.md) T9). Never translate developers' pictures word for word (heartbeat, green tests, gap, finding).

## What gives it away

Each of these is fine once. Repeated, or as the automatic answer to an English word, they mark the text. Numbers and more in [ai-output.md](references/ai-output.md) A0.

| Instead of | Write |
|---|---|
| аль хэдийн хадгалсан | хадгалсан байна, хадгалчихсан |
| хараахан ирээгүй байна | одоогоор ирээгүй байна |
| асуудал хэвээр үлдсэн | асуудал шийдэгдээгүй байна |
| хүлээгдэж буй төлбөр | ороогүй байгаа төлбөр |
| амжилтгүй боллоо | -ж чадсангүй, -сангүй |
| алдаа өгсөн | алдаа заасан, алдаа гарсан |
| системийн зан төлөв | яаж ажилладаг нь |
| гурван олдвор, цоорхой | гурван асуудал, дутуу зүйл |
| тест ногоон гарсан | тестээр шалгахад бүгд зөв гарсан |
| таны шийдвэр хэрэгтэй | аль нь болохыг хэлээрэй |
| "тул" in every sentence | учраас, болохоор, -аад, or a new sentence |
| зөвхөн менежер батална | менежер л батална |
| noun + хийх, хийгдэх | the verb |
| уулзалт зохион байгуулагдахаар төлөвлөгдөж байна | уулзалт зохион байгуулахаар төлөвлөж байна |
| олон номууд | олон ном |

Chatbot text also has lines to the requester ("Мэдээж. Иймэрхүү пост болно:"), which go; many sentences opening with Мөн, Иймд, Юуны өмнө, of which about one in five stays; unnamed experts, which are flagged, never given a name; placeholders, which are kept and listed.

## Leave alone

When editing, keep formal formulas, paired words, long sentences, particles, news and official passives ("хуулиар хамгаалагдсан"), and school-essay structure. Do not restyle legal text. Never add what chatbots leave out (particles, questions, the author's opinion) to somebody's text.

Test: would a Mongolian teacher mark it wrong, or would the reader stumble? If neither, leave it.

## Process

1. Name the job, the reader, and the register. Read the files for that job.
2. **Editing:** choose the level. **Light** (most texts): up to a third of the sentences have problems; fix only those. **Selective:** up to half. **Full:** more than half; re-say each paragraph from its meaning. Removing chatbot lines does not raise the level. **Writing or translating:** say it, then write it.
3. Read the result alone, as the reader. Replace anything nobody would say aloud.
4. Check against the source, line by line: every fact, number and condition still there, nothing new, not colder, no labels on people, placeholders intact. **Small words are facts too:** "yet", "only", "automatically", "by default", "by Friday", "must" or "may", "rejected" or "cancelled". Plain wording that loses one of them is a mistake. Fix anything that fails.

## Output

- **Translation, screen text, documents, new text:** give the finished text. If needed add a line `---` and at most three short notes: what the source left unclear, and terms the user should confirm. If the user asked for a fixed format, keep the notes outside it.
- **Edit of a short text (up to about 10 sentences):** the final text, a line `---`, then at most three lines on what changed and what the author must check.
- **Edit of a longer text, or when the user asks why:** five parts, with these headings or their English if the user writes in English. **Дүгнэлт** (one line: style, source, fine or not), **Засвар хийсэн зүйлс** (each change, quoting the original), **Хэвээр үлдээсэн зүйлс** (native features kept on purpose), **Засварласан хувилбар** (the final text), **Анхаарах** (placeholders, claims to check, where the author's own view would help).
- **Nothing to change:** say "засвар шаардлагагүй" and one line why. Removing a chatbot wrapper counts as a change.
- **Several versions:** remove the wrapper, keep every version apart, edit each lightly.
- **"Final text only" or embedded use:** only the text. **Files:** edit the prose in place.

## More files

| Read | When |
|---|---|
| [references/translationese.md](references/translationese.md) | translated text, calques, foreign words |
| [references/rhythm-and-grammar.md](references/rhythm-and-grammar.md) | repeated endings, "нь", joining sentences |
| [references/voice.md](references/voice.md) | dry or generic text |
| [references/register-and-tone.md](references/register-and-tone.md) | formal, honorific, or unclear register |
| [references/typography.md](references/typography.md) | emoji, bold, dashes |
| [references/examples.md](references/examples.md) | worked examples |
| [references/mongolian-principles.md](references/mongolian-principles.md) | the principles in detail |
| [references/sources.md](references/sources.md) | sources |

**Scripts (optional, Python 3):** `python ${CLAUDE_SKILL_DIR}/scripts/mn_markers.py FILE` lists problems, overused words with a native replacement, and Latin letters inside Cyrillic words (add `--register ui` for screen text, `--register manual` for guides). `python ${CLAUDE_SKILL_DIR}/scripts/mn_compare.py SOURCE RESULT` checks tone, numbers, quotes, and placeholders. When your reading finds more, your reading wins.
