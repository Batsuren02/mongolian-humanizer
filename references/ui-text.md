# Дэлгэцийн бичвэр (buttons, labels, messages, dialogs)

For text people read on a screen while they work. The reader is a cashier or a clerk, not a developer. They must understand it in one look.

**Evidence.** Wording was checked against 28.7 million words of Mongolian web text from before 2020 **[өгөгдөл]**. Google's Android Mongolian was used for form only (which ending a button or an error takes). Do not copy its wording: "боломжтой", "-хын тулд" and "амжилтгүй боллоо" are 18 to 600 times as frequent there as in native text. The example strings below were written for this file, not taken from an app **[дүгнэлт]**.

Contents: U1 which ending · U2 dialogs · U3 errors · U4 states · U5 calques · U6 placeholders · U7 check

## U1. Which ending for which element

| Element | Form | Example |
|---|---|---|
| Button, menu command | verb in -х | Хадгалах, Устгах, Илгээх, Болих |
| Field, column, tab | noun, no verb | Утасны дугаар, Нийт дүн, Захиалга |
| Instruction | -на уу | Дүнгээ оруулна уу |
| Friendly hint | -аарай | Баримтаа аваарай |
| Done just now | active -лаа | Хадгаллаа, Захиалга илгээлээ |
| State | -сан байна, -тай, -гүй | Ээлж нээлттэй байна; Бүртгэлгүй |
| In progress | -ж байна | Хэвлэж байна… |
| Question | …-х уу? | Захиалгыг цуцлах уу? |
| Failed | -ж чадсангүй, -сангүй | Хэвлэж чадсангүй. Цаасаа шалгана уу. |
| Empty list | алга, олдсонгүй | Захиалга алга |

- No full stop after a button, label, state, or short result. A message of two or more sentences has full stops.
- One element, one form on the whole screen. Do not mix "Хадгалах" with "Устгана".
- A button names the action, not a noun made from it: "Буцаах", not "Буцаалт хийх".
- Use one word for one thing everywhere (бараа stays бараа, never бүтээгдэхүүн on the next screen). For a shop visitor write "үйлчлүүлэгч"; "хэрэглэгч" is a person with a login.
- Address the reader as "Та", but leave out "Та", "Таны", "Танд" where it is clear. Google's text has "таны" about 45 times as often as native text.

## U2. Dialogs

Ask about the act itself and repeat its verb on the button. "итгэлтэй байна уу" is "are you sure" word for word.

> **Before:** Та энэ барааг устгахдаа итгэлтэй байна уу? Энэ үйлдлийг буцаах боломжгүй.
> **After:** Энэ барааг устгах уу? Устгавал буцааж болохгүй.

Buttons: "Устгах" / "Болих". "Болих" closes the dialog. "Цуцлах" voids an order or a booking, so never use it to close a dialog about an order.

## U3. Errors

Say what did not happen, then what to do next. Leave out the cause when the reader can do nothing with it.

> **Before:** Өөрчлөлтийг хадгалах үйлдэл амжилтгүй боллоо. Дахин оролдоно уу.
> **After:** Өөрчлөлтийг хадгалж чадсангүй. Дахин оролдоно уу.

> **Before:** Хүлээх хугацаа дууслаа.
> **After:** Хариу ирсэнгүй. Дахин оролдоно уу.

- "-сангүй" when the thing did not come or happen (Төлбөр орсонгүй), "-ж чадсангүй" when the system tried (Илгээж чадсангүй).
- When the outcome is unknown, say so, and say what not to do: "Төлбөр орсон эсэх тодорхойгүй. Дахин бүү уншуулаарай." Never turn "unknown" into "failed".
- Error on a device: "алдаа заалаа", not "алдаа өгсөн".

## U4. States: name what is missing

"Pending" has no Mongolian twin. "Хүлээгдэж байна" does not say who waits for what. Name the missing step:

| English | Say |
|---|---|
| Pending (nothing more is known) | Хүлээж байна, and tell the user which strings these are |
| Payment pending | Төлбөр хүлээж байна; Төлбөр ороогүй байна |
| Pending approval | Батлаагүй; Зөвшөөрөл хүлээж байна |
| Not sent yet | Одоогоор илгээгээгүй |
| In progress | Хийж байна |
| Incomplete | Дутуу |
| Read-only | Зөвхөн харах |
| Default price | Үндсэн үнэ |

If the program shows one status for several cases, do not guess and narrow the meaning.

## U5. Screen calques and what to write

| Calque | Write | Why |
|---|---|---|
| итгэлтэй байна уу | …-х уу? | see U2 |
| амжилттай …лаа (амжилттай хадгаллаа) | Хадгаллаа | the ending already says it is done; native text has "хадгаллаа" four times as often |
| -х боломжгүй | -ж болохгүй (not allowed), -ж чадахгүй (not able) | fine now and then in formal text; on a screen it hides which one is meant |
| хүлээгдэж байна | хүлээж байна, or U4 | "хүлээгдэж" hides who waits |
| сонголт хийнэ үү | Бараагаа сонгоно уу | name what to choose; if it is not known, "Аль нэгийг нь сонгоно уу" |
| хүлээх хугацаа дууслаа | Хариу ирсэнгүй | for a request that got no answer. An expired session is different: "Дахин нэвтэрнэ үү" |
| аль хэдийн | leave out: Энэ купоныг ашигласан байна | "-сан байна" already says "already" |
| хараахан | одоогоор …-аагүй байна, or leave out | keep "одоогоор" when the thing is still expected: "Одоогоор даалгавар өгөөгүй байна" |
| автоматаар | leave out when it is clear the program does it: Интернэт ороход илгээнэ. Keep it once when the reader must know they need not act | "өөрөө" suits things (Цонх өөрөө хаагдана), not decisions |
| хийгдлээ (хадгалах үйлдэл хийгдлээ) | Хадгаллаа | verb, not "үйлдэл" + passive |

## U6. Placeholders and code

- Keep `{name}`, `%s`, `%(total)d`, `${x}`, `<b>` exactly, each as many times as in the source. They may move: Mongolian puts the whole before the part, and modifiers before the noun.
- **Never glue a case ending to a placeholder.** The vowel (-ын/-ийн, -аас/-ээс) depends on a word you cannot see. Put a noun after it: "{name} ажилтныг", "{count} ширхэгээс", "«{product}» барааг". For a date or a deadline use a label: "Төлөх эцсийн өдөр: {date}".
- No plural after a number: "{count} бараа" is right for 1 and for 100. English plural forms all get the same Mongolian text.
- Write button names exactly as they are on the screen, in « »: «Хадгалах» товчийг дарна уу. If the source gives English names and you do not know the Mongolian screen, keep the English name and add the meaning once, «Accept» (хүлээн авах), and say so in your note.

> **Before:** {count}-ын {total} барааг харуулж байна.
> **After:** Нийт {total} барааны {count} нь харагдаж байна.

## U7. Check before you hand it over

1. Read each string alone, without the English. Would a cashier know what happened and what to press? Then compare with the English: is "yet", "only", "by", "already" still understood?
2. Is it no longer than the source? If it is, look for a noun + хийх, "боломжтой", "амжилттай", "Таны".
3. Run `python scripts/mn_markers.py --register ui FILE` and, for a translation, `python scripts/mn_compare.py SOURCE FILE` for placeholders and numbers.
4. List the strings where the source was unclear (one status for several cases, a button without context) instead of guessing silently.
