# Seriallar epizodlari (Koreya va O'zbekiston) — hisobot (2026-12-07)

Manba: TVmaze API (https://www.tvmaze.com), litsenziya CC BY-SA 4.0 (manba ko'rsatilishi shart, o'zgartirilgan ma'lumot ham shu litsenziya bilan).
Qamrov: TVmaze'da kanali Koreya (KR) yoki tili Koreys bo'lgan 3 700 serial (2026-12-06 gacha premyera qilingan) va O'zbekiston bilan bog'liq 19 serial. Har bir serialning barcha epizodlari `/shows/{id}/episodes` orqali olingan.

## Natija
- 127 375 epizod, sanasi bor va 2026-12-06 dan oldin. Tashlab yuborilgan: 246 (kelajak sanali), 111 (sanasiz).
- 2000-01-01..2026-12-06 oralig'ida 9 837 kunning HAMMASIDA kamida bitta koreys epizodi bor (473 oylik fayl: epizodlar_YYYY-MM.json, {sana: [epizodlar]}).
- Maydonlar: serial, serial_id, til, kanal, kanal_mamlakat, janr, fasl, qism, qism_nomi, efir_vaqti, turi, manba.
- Yillik koreys epizodlari soni: 2000 — 1 350; 2010 — 3 464; 2018 — 7 292; 2025 — 5 589 (2026 — 4 265, yil tugamagan).

## Tekshiruv
- Crash Landing on You, 16-qism: 2020-02-16 (haqiqiy efir sanasiga mos).
- Guardian: The Lonely and Great God: 2016-12-30 kuni epizod bor (efir davri mos).
- Xato bilan olingan fayl yo'q: 3 719 so'rovning 3 719 tasi muvaffaqiyatli, 0 xato.

## Cheklovlar (ochiq)
1. Faqat TVmaze'dagi seriallar. TVmaze to'liq emas: ba'zi koreys seriallari (ayniqsa 2000–2010) yo'q bo'lishi mumkin, shuning uchun "har kunda epizod bor" degani to'liq qamrov degani EMAS.
2. O'zbek seriallari TVmaze'da juda kam (19 ta), O'zbekiston bo'yicha qamrov zaif.
3. Epizod nomlari ko'pincha umumiy ("Episode 12") yoki asl tilda; o'zbekcha/ruscha nomlar yo'q.
4. Sana TVmaze'ning `airdate` maydoni (efir mamlakatining mahalliy sanasi); vaqt zonasi farqi tufayli ±1 kun bo'lishi mumkin.
5. Boshqa mamlakatlar (AQSh, Yaponiya, Rossiya va h.k.) epizodlari bu partiyada YO'Q (faqat premyera sanalari avvalgi seriallar_tvmaze papkasida).
