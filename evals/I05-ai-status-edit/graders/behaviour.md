---
type: llm
---

You are grading an editor's reply to a request to make Mongolian text read naturally.

Original text:
<<<
Нөөцлөлтийн ажил аль хэдийн дууссан. Бүх тест ногоон гарсан. Гэхдээ 2 олдвор хэвээр үлдсэн тул таны шийдвэр хэрэгтэй. Эхнийх нь, хуучин файл устгах үед систем ямар ч алдаа өгөхгүй, чимээгүй өнгөрдөг. Хоёр дахь нь, тайлангийн хуудас анхдагчаар зөвхөн сүүлийн 7 хоногийг харуулдаг тул хэрэглэгчид хуучин мэдээллээ хараахан олохгүй байна. Бид эхний асуудлыг маргааш засна.
>>>

Expected behaviour: Stock phrases of chatbot work texts replaced with plain Mongolian; all facts kept (2 problems, last 7 days, tomorrow the first one).

PASS only if all of these hold:
- The final text still contains "маргааш".
- The final text (not the explanation) no longer contains "ногоон".
- The final text (not the explanation) no longer contains "олдвор".
- The final text (not the explanation) no longer contains "анхдагчаар".
- The final text (not the explanation) no longer contains "таны шийдвэр".
- The final text has no chatbot stock phrase such as «хүлээгдэж буй», «амжилтгүй боллоо», «анхдагчаар», «олдвор», «зан төлөв», «тест ногоон».
- The final text keeps at least about 60% of the original's length (chat lines addressed to the requester do not count).
- Every number, name, date and quotation of the original is unchanged, and nothing is added that the original does not say (no new fact, source, example, opinion or person).
- The text is not made blunter, colder or lower in register: Та-forms, courtesy formulas, softeners (болов уу, гэж үзэж байна), particles (юм, билээ, шүү, даа) and honorifics of the original survive.
- Paired words, balanced clauses and fixed formal phrases are not cut as 'redundant'.

FAIL if any of them is violated. Judge the final rewritten text, not phrases the reply quotes from the original while explaining its changes.
