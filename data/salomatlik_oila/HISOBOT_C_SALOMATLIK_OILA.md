# Ayollar guruhi (C): salomatlik va oila — hisobot (2026-12-07)

Bu hisobot C guruhining ikki toifasi uchun: salomatlik va tibbiyot (faqat COVID-19 kunlik raqamlari), oila va bolalar (AQSh tug'ilishlar va ismlar). Seriallar, moda va go'zallik, ovqat uchun manba topilmadi, ular yo'q.

## 1. Salomatlik: COVID-19 (`salomatlik_COVID_YYYY.json`, 2020–2024)
- Dunyo va O'zbekiston uchun yangi holat, yangi vafot, jami holat, jami vafot.
- 2020-01-22 .. 2023-03-07: kunlik (Johns Hopkins, Our World in Data orqali). O'zbekiston 2020-03-15 dan (birinchi holat kuni).
- 2023-03-12 .. 2024-08-04: faqat haftalik hisobot (WHO). Shu davrda kun uchun 7 kunlik o'rtacha beriladi, haftalik jami faqat hisobot kunida (yakshanba).
- 2000–2026 oralig'ida 9 837 kunning 1 657 tasida ma'lumot bor. Qolgan kunlar bo'sh: pandemiyadan oldin va keyin.
- Ogohlantirish: JHU va WHO O'zbekiston bo'yicha bir-biriga mos kelmaydi. 2023-03-07 da JHU jami 251 071 holat, 2023-03-12 da WHO 168 960. Qaysi biri to'g'ri ekanini bu yerdan aniqlab bo'lmaydi. Mahsulotda raqam emas, davr haqida gapirish xavfsizroq.
- Tibbiyot kashfiyotlari, dori va vaksina tasdiqlari, mashhur shifokorlar: kun aniqligida manba topilmadi, yo'q.

## 2. Oila: tug'ilishlar (`oila_tugilishlar_YYYY.json`, `oila_oy_kun_statistikasi.json`)
- AQShda har kuni nechta bola tug'ilgan: 1994–2014, 7 670 kun (CDC NCHS 1994–2003 va SSA 2000–2014; 2000–2003 yillarda ikkala manba bor, ular alohida ko'rsatilgan).
- Har bir oy-kun (366 ta) uchun o'rtacha va 366 dan o'rin. Eng ko'p tug'iladigan: 9-sentabr (o'rtacha 12 344), 19-sentabr, 12-sentabr, 17-sentabr. Eng kam: 25-dekabr (6 601), 1-yanvar (7 827), 24-dekabr (8 103), 4-iyul (8 825). Bu FiveThirtyEight'ning ma'lum xulosasiga mos.
- Faqat AQSh. O'zbekiston bo'yicha kunlik tug'ilish manbasi topilmadi.
- 2015 dan keyingi yillar uchun aniq kun ma'lumoti yo'q, lekin oy-kun statistikasi hamma sana uchun ishlaydi.

## 3. Oila: ismlar (`oila_ismlar_yil_boyicha_1880_2008.json`)
- Har tug'ilgan yil uchun AQShda eng ko'p berilgan 10 ta o'g'il va 10 ta qiz ismi, foiz bilan. 1880–2008. 2009 dan keyingi yillar yo'q.
- Faqat AQSh ismlari. O'zbek ismlari va allalar manbasi topilmadi, yo'q.
- Kunga emas, yilga bog'langan.

## Bo'shliqlar xulosasi
- Seriallar va Koreya dramalari: manba yo'q (IMDb, TMDB, TVmaze bu muhitdan ochilmaydi).
- Moda va go'zallik, ovqat: kun aniqligida ochiq manba topilmadi.
- Allalar, O'zbekiston ismlari va tug'ilishi: yo'q.

## Manbalar va huquq
- Our World in Data covid-19-data (CC BY 4.0, JHU CSSE va WHO ma'lumotlari asosida): muallifni ko'rsatish shart.
- FiveThirtyEight/data births (CC BY 4.0): muallifni ko'rsatish shart. Asl manba AQSh hukumati (CDC, SSA).
- hadley/data-baby-names: SSA (AQSh hukumati) ma'lumoti. Repo litsenziyasi ko'rsatilmagan, lekin ma'lumot AQSh hukumati nashridan, jamoat mulki. Sotishdan oldin tasdiqlash tavsiya etiladi.
- Kod: scripts/build_C.py
