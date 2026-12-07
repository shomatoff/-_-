# Kun Kaliti — ma'lumotlar bazasi (qoralama)

Tug'ilgan sanani kiritsangiz, shu kuni dunyoda nima bo'lgani ko'rsatiladi. Ma'lumot faqat sanaga bog'liq, shuning uchun hamma narsa oldindan tayyorlangan statik fayllar (har yil uchun bitta JSON).

**Katta fayllar qismlarga bo'lingan.** 900 KB dan katta JSON fayllar (ob-havo, o'yinlar, futbol, Vikipediya, seriallar, dunyo) endi papkalardagi `qismlar/` ichida, oy bo'yicha: `nom__YYYY-MM.json` (Vikipediya kunlari `nom__MM`). Sabab: ba'zi o'quvchi vositalar (masalan, Claude Design) 1 MB dan katta GitHub fayllarini o'qiy olmaydi. Mazmuni o'zgarmagan.

Qoida: hech narsa uydirilmaydi, har faktning manbasi bor, bo'shliqlar ochiq aytiladi. Har toifa papkasida `HISOBOT_*.md` bor: qamrov, bo'shliqlar, manbalar, huquq.

| Papka | Toifa | Davr |
|---|---|---|
| data/osmon_musiqa | Osmon (hisoblangan) va musiqa (Billboard Hot 100) | 2000–2026 |
| data/futbol | Futbol: o'yinlar, tug'ilganlar, transferlar | 1980–2026 |
| data/dunyo_voqealari | Dunyo voqealari va mashhurlar | |
| data/obhavo_toshkent_samarqand, data/obhavo_uzbekiston | Ob-havo (NOAA GSOD), O'zbekiston stansiyalari | 2000–2020 |
| data/kino | Kino: kassa va chiqishlar | |
| data/texnologiya | Dasturiy ta'minot versiyalari | |
| data/jang_sporti | UFC va jang sporti | |
| data/oyinlar | Video o'yinlar | 1971–2026 |
| data/avtomobillar | Avtomobillar: Formula 1 (CC BY 4.0, muallif F1DB ko'rsatilsin) | 1950–2026 |
| data/salomatlik_oila | COVID kunlik (OWID, CC BY 4.0), AQSh tug'ilishlar (FiveThirtyEight, CC BY 4.0), ismlar | 1880–2024 |
| data/vikipediya_shu_kuni | Dunyo voqealari, tug'ilganlar, vafotlar, bayramlar (Vikipediya, CC BY-SA 4.0, inglizcha) | 366 kun, 1900–2026 |
| data/seriallar_tvmaze | Seriallar premyera kunlari, Koreya dramalari (TVmaze, CC BY-SA 4.0) | 1950–2026 |
| data/seriallar_epizodlar | Koreya (3 700) va O'zbekiston (19) seriallarining har bir epizodi efir sanasi bilan (TVmaze, CC BY-SA 4.0) | 2000–2026, 127 375 epizod |
| data/obhavo_uzbekiston_2021_2025 | O'zbekiston ob-havosi (NOAA) | 2021–2025 |
| data/moda_ovqat_tibbiyot_wikidata | Moda, ovqat, tibbiyot: shu kuni tug'ilgan va tashkil topganlar (Wikidata, CC0) | 366 kun |
| data/kalendar_burj_muchal | Hafta kuni, burj (tropik, chegara kunlari bilan), xitoy muchali, hijriy sana, oy fazasi, bayramlar (hisoblangan, astronomiya) | 1900-01-01..2026-12-06 |
| data/futbol_klub_1980_1992 | Klub o'yinlari 1980–1993 (Angliya 1-4 div., Germaniya, Fransiya, Ispaniya, Italiya va b., Chempionlar kubogi), faqat natija | 50 617 o'yin |
| data/HISOBOT_ANIQLIK.md | Har toifaning aniqlik darajasi | |
| data/moda_ovqat_tibbiyot_wikidata/nomlar_uz_ru_en.json | Wikidata yorliqlari uz/ru/en (CC0), 2 078 yozuv; en 100%, ru 85%, uz 21%. Yo'q joyda null, uydirilmagan. | |
| data/tekshiruv | Kun-ma-kun tekshiruv natijasi 2000–2026 (skript: skriptlar/tekshir_hamma_kunlar.py, hisobot: dizayn/HISOBOT_KUNMA_KUN_TEKSHIRUV.md) | |
| data/_xom_manbalar | Brauzer orqali olingan xom fayllar | |
| skriptlar | Hamma ma'lumotni yig'ish kodi | |

## Huquq haqida ogohlik
Ba'zi manbalar (Billboard, Box Office Mojo, UFCStats, Transfermarkt, Steam/IGDB/Metacritic birlashmasi) uchun ma'lumotdan foydalanish huquqi tekshirilmagan. Sotishdan oldin tekshirish shart. Repo ochiq bo'lsa, bu fayllarni yopiq qilish tavsiya etiladi.
