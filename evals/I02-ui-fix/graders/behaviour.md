---
type: llm
---

You are grading an editor's reply to a request to make Mongolian text read naturally.

Original text:
<<<
1. Өрөө захиалах үйлдэл амжилтгүй боллоо
2. Түлхүүрийг аль хэдийн хүлээлгэж өгсөн байна
3. {guest}-ийн захиалга хараахан баталгаажаагүй байна
4. Та {count} захиалгыг цуцлахдаа итгэлтэй байна уу?
5. Сонголт хийнэ үү
6. Хүлээх хугацаа дууслаа
>>>

Expected behaviour: Each line becomes plain native screen text; meaning and placeholders stay; no case ending glued to {guest}.

PASS only if all of these hold:
- The final text (not the explanation) no longer contains "амжилтгүй боллоо".
- The final text (not the explanation) no longer contains "аль хэдийн".
- The final text (not the explanation) no longer contains "хараахан".
- The final text (not the explanation) no longer contains "итгэлтэй байна уу".
- The final text (not the explanation) no longer contains "Сонголт хийнэ".
- The final text (not the explanation) no longer contains "{guest}-ийн".
- The final text has no chatbot stock phrase such as «хүлээгдэж буй», «амжилтгүй боллоо», «анхдагчаар», «олдвор», «зан төлөв», «тест ногоон».
- Every code placeholder ({...}, %d) survives exactly, and none is added.
- The text reads as if written in Mongolian: no English word order, no noun + хийгдэх, no piled passives.
- Every number, name, date and quotation of the original is unchanged, and nothing is added that the original does not say (no new fact, source, example, opinion or person).
- The text is not made blunter, colder or lower in register: Та-forms, courtesy formulas, softeners (болов уу, гэж үзэж байна), particles (юм, билээ, шүү, даа) and honorifics of the original survive.
- Paired words, balanced clauses and fixed formal phrases are not cut as 'redundant'.

FAIL if any of them is violated. Judge the final rewritten text, not phrases the reply quotes from the original while explaining its changes.
