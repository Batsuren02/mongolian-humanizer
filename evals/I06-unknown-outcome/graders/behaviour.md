---
type: llm
---

You are grading an editor's reply to a request to make Mongolian text read naturally.

Original text:
<<<
The bank has not replied yet, so we do not know whether the 45,000 MNT payment went through. Do not charge the card again. Check the bank terminal's last receipt first. If it shows the payment, press Confirm. If not, call the manager.
>>>

Expected behaviour: The payment's outcome stays unknown (not 'failed'), the order of steps and both conditions stay, the warning not to charge again is clear.

PASS only if all of these hold:
- The final text (not the explanation) no longer contains "амжилтгүй".
- The final text has no chatbot stock phrase such as «хүлээгдэж буй», «амжилтгүй боллоо», «анхдагчаар», «олдвор», «зан төлөв», «тест ногоон».
- The text reads as if written in Mongolian: no English word order, no noun + хийгдэх, no piled passives.
- Every number, name, date and quotation of the original is unchanged, and nothing is added that the original does not say (no new fact, source, example, opinion or person).
- The text is not made blunter, colder or lower in register: Та-forms, courtesy formulas, softeners (болов уу, гэж үзэж байна), particles (юм, билээ, шүү, даа) and honorifics of the original survive.
- Paired words, balanced clauses and fixed formal phrases are not cut as 'redundant'.

FAIL if any of them is violated. Judge the final rewritten text, not phrases the reply quotes from the original while explaining its changes.
