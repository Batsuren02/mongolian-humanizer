---
type: llm
---

You are grading an editor's reply to a request to make Mongolian text read naturally.

Original text:
<<<
delete_confirm = Are you sure you want to delete the booking for {guest}? This cannot be undone.
save_failed = Failed to save. Please try again.
already_paid = This booking has already been paid.
status_pending = Payment pending
rooms_left = Only {count} rooms left
btn_cancel = Cancel
pin_error = Wrong PIN. %d attempts remaining.
>>>

Expected behaviour: Short screen text in native Mongolian: a question without 'итгэлтэй байна уу', '-ж чадсангүй' for failure, the missing step for 'pending', every placeholder kept with no case ending glued to it.

PASS only if all of these hold:
- The final text (not the explanation) no longer contains "итгэлтэй байна уу".
- The final text (not the explanation) no longer contains "аль хэдийн".
- The final text (not the explanation) no longer contains "хүлээгдэж".
- The final text has no chatbot stock phrase such as «хүлээгдэж буй», «амжилтгүй боллоо», «анхдагчаар», «олдвор», «зан төлөв», «тест ногоон».
- Every code placeholder ({...}, %d) survives exactly, and none is added.
- The text reads as if written in Mongolian: no English word order, no noun + хийгдэх, no piled passives.
- Every number, name, date and quotation of the original is unchanged, and nothing is added that the original does not say (no new fact, source, example, opinion or person).
- The text is not made blunter, colder or lower in register: Та-forms, courtesy formulas, softeners (болов уу, гэж үзэж байна), particles (юм, билээ, шүү, даа) and honorifics of the original survive.
- Paired words, balanced clauses and fixed formal phrases are not cut as 'redundant'.

FAIL if any of them is violated. Judge the final rewritten text, not phrases the reply quotes from the original while explaining its changes.
