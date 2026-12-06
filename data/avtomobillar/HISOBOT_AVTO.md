# Avtomobillar — hisobot (2026-12-07)

Toifa ikki qismdan iborat edi: Formula 1 (tayyor) va oddiy avtomobil modellari chiqqan kunlari (manba topilmadi).

## Nima bor: Formula 1
- `avto_F1_YYYY.json`: har kun uchun shu kuni o'tgan Formula 1 poygalari (nomi, trassa, joy, g'olib, podium, pole, eng tez aylanish, chempionlik hal bo'lganmi), shu kuni tug'ilgan va vafot etgan Formula 1 haydovchilari (ism, yutuqlar, chempionliklar, vafotda yoshi).
- `avto_F1_coverage.csv`: har kun uchun poyga/tug'ilgan/vafot soni. `avto_build_log.json`: umumiy hisob.
- 1950-01-01 dan 2026-12-06 gacha 28 099 kundan 1 957 tasida ma'lumot bor. 1172 poyga, 921 haydovchi (hammasining tug'ilgan kuni bor, 517 tasining vafot kuni bor).
- Oy-kun bo'yicha 366 dan faqat 3 tasida Formula 1 hodisasi yo'q: 4-yanvar, 8-yanvar, 17-fevral.

## Tekshiruv
Senna vafoti 1994-05-01 (34 yosh) ✓, Verstappen birinchi chempionlik poygasi 2021-12-12 ✓, Hamilton tug'ilgan kuni 1985-01-07 ✓, Verstappen 1997-09-30 ✓, birinchi poyga 1950-05-13 (Farina) ✓, Hamilton Turkiya 2020-11-15 ✓, Hunt Germaniya 1976-08-01 ✓.

## Bo'shliqlar (halol)
- Oddiy avtomobillar (Ford Model T, VW Beetle, Tesla Model S va boshqalar) chiqqan kunlari: kun aniqligida ochiq manba topilmadi (faqat yil darajasidagi ro'yxatlar bor). Hech narsa to'qilmadi, to'ldirilmadi.
- Boshqa poyga turlari (Le Mans, Rally, NASCAR, MotoGP, Formula E, Indy 500) yo'q.
- 2026-12-06 Abu Dhabi Gran-prisi qatori bor, lekin natijasi manba nusxasida hali yo'q (`natija_bor: false`).
- Poyga boshlanish vaqti faqat yaqin yillarda bor (UTC).
- Haydovchi nomlari qisqa shaklda (`ism`), to'liq huquqiy nomi `to'liq_ism` maydonida.

## Manba va huquq
F1DB (github.com/f1db/f1db), litsenziya CC BY 4.0: foydalanish mumkin, sotish ham mumkin, lekin muallifni ko'rsatish (attribution) SHART. Ilovada "Ma'lumot: F1DB (CC BY 4.0)" deb yozish kerak. Kod: scripts/build_cars.py
