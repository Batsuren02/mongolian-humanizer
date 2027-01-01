---
type: llm
---

You are grading an editor's reply to a request to make Mongolian text read naturally.

Original text:
<<<
The backup runs automatically every night at 02:00. If a branch is offline, its files are skipped and marked as pending. They are copied as soon as the branch is back online. Backups older than 30 days are deleted automatically. Only an administrator can restore a backup, and a restored backup cannot be undone.
>>>

Expected behaviour: Native sentences with the system, the branch and the administrator as subjects. All facts kept: 02:00, 30 days, skipped files, only an administrator, cannot be undone.

PASS only if all of these hold:
- The final text still contains "02:00".
- The final text still contains "30".
- The final text (not the explanation) no longer contains "хүлээгдэж буй".
- The final text has no chatbot stock phrase such as «хүлээгдэж буй», «амжилтгүй боллоо», «анхдагчаар», «олдвор», «зан төлөв», «тест ногоон».
- The text reads as if written in Mongolian: no English word order, no noun + хийгдэх, no piled passives.
- Every number, name, date and quotation of the original is unchanged, and nothing is added that the original does not say (no new fact, source, example, opinion or person).
- The text is not made blunter, colder or lower in register: Та-forms, courtesy formulas, softeners (болов уу, гэж үзэж байна), particles (юм, билээ, шүү, даа) and honorifics of the original survive.
- Paired words, balanced clauses and fixed formal phrases are not cut as 'redundant'.

FAIL if any of them is violated. Judge the final rewritten text, not phrases the reply quotes from the original while explaining its changes.
