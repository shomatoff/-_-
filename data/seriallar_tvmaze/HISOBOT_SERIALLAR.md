# Seriallar va Koreya dramalari: TVmaze (2026-12-07)
Olingan yo'l: Javohirning Chrome brauzeri orqali api.tvmaze.com/shows (386 sahifa, hammasi).
## Nima bor
- `seriallar_YYYY.json`: har sana uchun shu kuni premyerasi bo'lgan seriallar (nomi, turi, til, janr, kanal va davlat, reyting, tugagan sanasi, IMDb id). Reyting bo'yicha tartiblangan.
- `seriallar_koreya.json`: tili koreys yoki kanali Koreyadan bo'lgan 3 703 serial (3 567 tasi 2000 yildan keyin).
- `seriallar_coverage_2000_2026.csv`, `seriallar_build_log.json`.
- Jami 91 853 serial, 88 157 tasida premyera kuni bor (3 696 tasida yo'q, kiritilmagan).
- 2000-01-01 .. 2026-12-06: 9 837 kundan 9 295 tasida kamida bitta serial premyerasi bor. Hamma 366 oy-kunda (1980+) bor.
## Tekshiruv
Game of Thrones 2011-04-17, Breaking Bad 2008-01-20, Stranger Things 2016-07-15, Squid Game 2021-09-17, Crash Landing on You 2019-12-14, Friends 1994-09-22, The Simpsons 1989-12-17: to'g'ri.
## Bo'shliqlar
- Faqat PREMYERA kuni. Har epizod efir kuni yo'q.
- TVmaze katalogi ko'proq Ingliz tilidagi va AQSh/Yevropa seriallarini qamraydi; Koreya, O'zbekiston va Rossiya seriallari to'liq emas bo'lishi mumkin.
- Ba'zi yozuvlar kelajakdagi (2027 gacha) rejalashtirilgan premyeralar.
- O'zbek seriallari alohida ajratilmagan.
## Huquq
TVmaze ma'lumoti CC BY-SA 4.0: "Ma'lumot: TVmaze.com (CC BY-SA 4.0)" deb ko'rsatish va share-alike SHART.
Kod: scripts/build_tv.py
