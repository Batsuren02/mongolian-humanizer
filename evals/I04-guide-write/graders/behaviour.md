---
type: llm
---

You are grading an editor's reply to a request to make Mongolian text read naturally.

Original text:
<<<
Write a short guide in Mongolian for reception staff (not IT people) from these notes:

- Open Bookings and find the guest by phone number.
- Press Check-in. An ID number is mandatory, the email is optional.
- If the room is not clean yet, the system does not allow check-in. Wait until housekeeping marks it as clean.
- The key card works until 12:00 on the last day by default. A manager can extend it up to 15:00.
- If the screen freezes, do not press Check-in again. The guest may be charged twice.
>>>

Expected behaviour: A short guide in plain steps: conditions first, button names in quotes, a warning that says what happens. Nothing lost (ID mandatory, email optional, 12:00, 15:00 by a manager, possible double charge) and nothing added.

PASS only if all of these hold:
- The final text still contains "12:00".
- The final text still contains "15:00".
- The final text has no chatbot stock phrase such as «хүлээгдэж буй», «амжилтгүй боллоо», «анхдагчаар», «олдвор», «зан төлөв», «тест ногоон».
- The text reads as if written in Mongolian: no English word order, no noun + хийгдэх, no piled passives.
- Every number, name, date and quotation of the original is unchanged, and nothing is added that the original does not say (no new fact, source, example, opinion or person).
- The text is not made blunter, colder or lower in register: Та-forms, courtesy formulas, softeners (болов уу, гэж үзэж байна), particles (юм, билээ, шүү, даа) and honorifics of the original survive.
- Paired words, balanced clauses and fixed formal phrases are not cut as 'redundant'.

FAIL if any of them is violated. Judge the final rewritten text, not phrases the reply quotes from the original while explaining its changes.
