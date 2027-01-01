# Гарын авлага, системийн баримт, тайлбар (manuals, system documents, explanations)

For text that teaches, describes a system, or explains what happened, to people who are not IT people: cashiers, operators, finance, managers.

Endings and sentence shapes were checked against native web text and native how-to pages **[өгөгдөл]**; the advice on order and length is this skill's **[зөвлөмж]**.

Contents: D1 before writing · D2 steps · D3 describing a system · D4 explaining an incident · D5 plain words for IT words · D6 joining ideas · D7 what to cut

## D1. Before writing

1. Who reads it, and what will they do after reading? Write only what they need for that.
2. Say it in your head to that person in Mongolian. Write down that, not the English or the code. For managers and finance stay neutral; "яахыг нь", "өгөөрэй" suit a colleague.
3. First sentence: what this is or what happened. Then what to do. Reasons last, and only if they help.

Keep every fact, number, limit and condition of the source. Short means fewer words, not fewer facts.

## D2. Steps

Native how-to pages write steps in plain -на, and join two small actions with a converb: "Файлаа сонгоод «Нээх» товчийг дарна." Use -на уу in a formal guide and -аарай for friendly advice. Pick one and keep it.

> **Before:** Буцаалт хийх үйлдлийг эхлүүлэхийн тулд захиалгын дэлгэц дээрх «Буцаах» товч дээр дарах шаардлагатай. Дараа нь барааны сонголтыг хийнэ.
> **After:** Захиалгаа нээгээд «Буцаах» товчийг дарна. Дараа нь буцаах бараагаа сонгоно.

- One step, one result. Say what the reader will see: "Цонх нээгдэнэ."
- Put the condition first: "Интернэт тасарвал…", "14 хоногоос хэтэрсэн бол…". Not "…, хэрэв … бол" at the end.
- Headings are verbs or plain nouns: "Бараа буцаах", not "Бараа буцаалтын үйл ажиллагаа".
- A warning says what not to do, then what happens if they do: "Дахин бүү дараарай. Дарвал хоёр удаа бүртгэгдэнэ."
- "Optional" and "required": "Шалтгаанаа заавал сонгоно. Тайлбар бичихгүй байж болно."

## D3. Describing a system

Name who does what. The program, the cashier, the manager and the branch are all good subjects. When the program does it, name it: "систем". Keep the subject the source talks about: if the request is waiting, write about the request, not about the right it would give.

> **Before:** Мэдээлэл ирмэгц дахин тооцоолол автоматаар хийгдэх бөгөөд ажлыг дахин ажиллуулах шаардлагагүй.
> **After:** Мэдээлэл ирэхэд систем дүнг дахин бодно. Та юу ч хийх хэрэггүй.

- A habit of the system is -даг or -на; an event is -сан. Do not write everything in -даг.
- "must": -х ёстой, заавал …-на, хэрэгтэй. These are more common than "шаардлагатай" in native text.
- "can": -ж болно (allowed), -ж чадна (able). "-х боломжтой" once, not in every line.
- "automatically": "систем …-на" usually says it. Say "автоматаар" once where it tells the reader they need not act, or where the system decides: "систем автоматаар татгалзана". "өөрөө" is for things that happen by themselves; the language council keeps it for persons, and "хүсэлтээс өөрөө татгалзана" reads as if a person withdrew.
- "only": the particle л is the native way: "Тайланг нягтлан л батална." Claude writes "зөвхөн" ten times as often as native text. One "зөвхөн" is still right where л could be read as "just": "Зөвхөн эцэг эх үзнэ".

## D4. Explaining an incident

Order: what stopped and when, who was affected, what is fixed, what is left, what the reader must do. One short paragraph each, or one sentence. Say the cause in plain words without changing it, or leave it out if the reader can do nothing with it.

> **Before:** Өгөгдлийн сангийн холболтын нөөц шавхагдсаны улмаас үйлчилгээ унасан. 3 гүйлгээ хүлээгдэж буй төлөвт хэвээр үлдсэн тул таны шийдвэр шаардлагатай.
> **After:** Өгөгдлийн санд зэрэг холбогдож болох тоо дүүрч, үйлчилгээ зогссон. 3 гүйлгээ шийдэгдээгүй байна. Яахыг нь та хэлж өгөөрэй.

Do not soften or hide what is not known: "Шалтгааныг нь олоогүй байна."

## D5. Plain words for IT words

Use the left column only for readers who build the software. The right column is a suggestion **[дүгнэлт]**: pick what is true in your case.

| IT word, literal translation | For everyone else |
|---|---|
| heartbeat, зүрхний цохилт | холболтоо шалгах дохио; "касс ажиллаж байгаагаа мэдэгдэнэ" |
| sync, синк хийх | сервер рүү илгээх; мэдээллээ тааруулах |
| cache | түр хадгалсан мэдээлэл |
| deploy, release | шинэ хувилбарыг гаргах, суулгах |
| bug | алдаа |
| log | бүртгэл; "систем юу хийснээ бичдэг бүртгэл" |
| tests are green, тест ногоон | тестээр шалгахад бүгд зөв гарлаа |
| tests failed, тест унасан | тестээр шалгахад алдаа гарлаа |
| finding, олдвор | илэрсэн алдаа, зөрчил, асуудал |
| gap, цоорхой | дутуу зүйл, орхигдсон зүйл |
| behaviour, зан төлөв | ажиллагаа; яаж ажилладаг нь |
| edge case, захын тохиолдол | ховор тохиолдол |
| default, анхдагчаар | өөрчлөхгүй бол …; анхнаасаа |
| manual check, гараар шалгах | хүн өөрөө шалгах; нэг бүрчлэн шалгах |
| fails silently, чимээгүй өнгөрөх | алдаа заалгүй өнгөрдөг |
| out of scope, хүрээнээс гадуур | энд хамаарахгүй |
| snapshot | тухайн үеийн хуулбар |
| request, хүсэлт timed out | хариу ирээгүй |

Well-known short forms stay (НӨАТ, КПИ, PIN, QR). A term the company uses on its screens stays as it is on the screen. The first time a needed term appears, explain it in a few words in the same sentence.

## D6. Joining ideas

Chatbots join almost every reason with "тул": 11 times the native rate **[өгөгдөл]**. Native writers spread it:

| Meaning | Native ways |
|---|---|
| because | учраас, болохоор, учир; or one chain with -аад, -ж |
| so | тийм болохоор, тэгэхээр, ингээд |
| but | харин, гэвч, гэхдээ, ч гэсэн |
| when, after | -хад, -хлаар, -аад, -сны дараа; "-магц" only for "the very moment" |
| if | -вал, бол |
| for example, that is | жишээлбэл, жишээ нь; өөрөөр хэлбэл, тодруулбал |

Do not replace every "тул". Two or three reasons in a page may use it; five in a row may not.

## D7. What to cut

- Sentences that announce the text ("Энэхүү баримт бичгийн зорилго нь…") unless a template asks for them.
- "амжилттай", "тус", "энэхүү", "уг", "дээрх" where nothing is lost.
- Bold inside sentences. Bold only the button names or the one warning, if anything.
- Dashes as pauses. Write two sentences.
- Words the reader does not need: file names, table names, job names, unless they must look them up.
