# Kun-ma-kun tekshiruv: 2000-01-01 .. 2026-12-07 (9 838 kun)

Skript: `skriptlar/tekshir_hamma_kunlar.py`. Natija fayli: `data/tekshiruv/natija_2000_2026.json` (har yil va toifa bo'yicha).

## Nima tekshirildi
Saytning ma'lumot yuklash qoidasi (fayl nomi, yil diapazoni, kalit) har bir kun uchun takrorlandi va yozuv MANBA bilan solishtirildi. Brauzerda ko'rinishi (DOM) bu skriptda tekshirilmagan: faqat saytga beriladigan ma'lumot.

| Toifa | Mos (tekshiruvdan o'tdi) | Mos emas | Shu kun yozuvi yo'q (ochiq bo'shliq) | Fayl yo'q | Sayt diapazoni tashqarisida |
|---|---|---|---|---|---|
| Kalendar (hafta kuni, yil kuni, burj, muchal, hijriy, oy) | 9837 | 0 | 1 | 0 | 0 |
| Ob-havo (Toshkent) | 9350 | 0 | 25 | 122 | 341 |
| Osmon (quyosh chiqishi/botishi) | 9837 | 0 | 1 | 0 | 0 |
| Musiqa (Billboard) | 9836 | 0 | 2 | 0 | 0 |
| Kino (AQSh kassa) | 9122 | 0 | 375 | 0 | 341 |
| Seriallar (premyera) | 9296 | 0 | 542 | 0 | 0 |
| Epizodlar (efir) | 9837 | 1 | 0 | 0 | 0 |
| O'yinlar | 6755 | 0 | 3022 | 61 | 0 |
| Futbol | 9485 | 0 | 353 | 0 | 0 |
| Dunyo voqealari (shu aniq sana) | 7490 | 0 | 2348 | 0 | 0 |
| Moda/ovqat/tibbiyot (kalendar kuni) | 9750 | 0 | 88 | 0 | 0 |

## Qanday solishtirildi (har toifa)
- Kalendar: hafta kuni, yil kuni, ISO hafta, hijriy sana (hijridate), Xitoy yili va yangi yil, oy yoritilishi (astronomy-engine, ±2%), burj Quyosh belgisiga mos (kun chegarasi hisobga olingan). Kalendar va Osmon fayllaridagi oy fazasi bir-biriga teng.
- Osmon: quyosh chiqishi/botishi (±1 daqiqa) va kun uzunligi qayta hisoblandi (Samarqand nuqtasi uchun, fayl shuni yozadi).
- Musiqa: jadval sanasi shanba va tanlangan kundan 0–6 kun keyin; o'rinlar ketma-ket.
- Kino: o'rinlar ketma-ket, tushum kamayish tartibida, manfiy emas. Mustaqil manba yo'q (Box Office Mojo skriptda qayta olinmagan).
- Seriallar: har kun premyera qilingan serial identifikatorlari TVmaze xom faylidagi bilan TENG (9 296 kun).
- Epizodlar: har kundagi (serial, fasl, qism) TVmaze xom epizod faylidagi bilan teng.
- Ob-havo: 2021–2025 qiymatlari NOAA GSOD xom faylidan qayta hisoblandi (°F→°C), hammasi mos. Boshqa yillar uchun faqat mantiq (min ≤ o'rtacha ≤ maks, yog'in manfiy emas), mustaqil xom manba bu skriptda yo'q.
- O'yinlar: yozuv kaliti chiqish sanasi; `do'kon_sanasi` ataylab boshqa maydon (hisobotda yozilgan), shuning uchun u kalitga teng bo'lmasligi xato EMAS. Faqat maydon mantig'i tekshirildi; Steam bilan qayta solishtirilmagan.
- Futbol: sayt qoidasi (uy|mehmon|hisob bo'yicha takrorni olib tashlash) takrorlandi; 25 069 takror o'yin sayt tomonidan olib tashlanadi (turli manbalar bir o'yinni beradi). O'yin natijasi mustaqil manba bilan qayta solishtirilmagan.
- Dunyo voqealari: sayt ko'rsatadigan yozuvlar (shu kalendar kun + aynan shu yil) Vikipediya xom faylidagi (`wiki_otd_all`) matnlar bilan TENG; `aniq_sana` fayllari bilan ham teng.

## Topilgan haqiqiy muammolar
1. **O'yinlar, 2026-10 va 2026-11 (61 kun) saytda chiqmaydi.** Fayl katta bo'lgani uchun bo'laklarga (`2026-10a`, `2026-10b`, `2026-11aa`, `ab`, `b`) bo'lingan, saytning yuklagichi esa `oyinlar_2026__2026-10.json` nomini so'raydi. Tuzatish saytda: yuklagich bo'lak nomlarini ham (a, b, aa, ab) sinab ko'rishi kerak. Dizayn vositasi limiti tugagach topshiriladi.
2. **Wikidata: bir odamning bir nechta tug'ilgan sanasi (135 kishi, 6,8%).** Ilgari birinchi sana jimgina tanlanardi. Endi ziddiyatli sanali odamlar chiqarib tashlanadi va `ziddiyatli_tugilgan_sanalar.json` ga yoziladi (108 ta yozuv kamaydi). Misol: Frederick Hopkins Wikidatada 1861-06-20 va 1861-06-22. Saytdagi 12 ta `moda_ovqat_tibbiyot_MM.json` nusxasi hali eski, loyihaga qayta yuklash kerak.
3. **Epizodlar 2024-05-10: bitta takror yozuv** ("My Sibling's Romance" 1x11). Repodagi fayl tuzatildi; sayt loyihasidagi nusxa eski.

## Ochiq bo'shliqlar (ma'lumot yo'q, uydirilmadi)
- Ob-havo: 2025-09-01 dan 2025-12-31 gacha 122 kun fayl yo'q; 2026 butun yil yo'q (NOAA hali yig'ilmagan). 2021–2025 da yana 25 kunda stansiyada qiymat yo'q.
- Kino: 2025-01-05 dan keyin 362 kun va 2020–2021, 2024 da 13 kun yozuv yo'q.
- Seriallar: 2000–2014 yillarda 542 kun bo'sh: manbada (TVmaze) shu sanada premyera qilingan serial yozuvi yo'q.
- O'yinlar: 2000–2018 yillarda 3 000 dan ortiq kunda shu kuni chiqqan o'yin yo'q (manbada shu sanali yozuv yo'q).
- Futbol: 2026 da faqat terma jamoa o'yinlari (114 kun); klub futbolining 2026 mavsumi yig'ilmagan, 227 kun bo'sh. 2007–2020 da 118 kunda va 2025 da 8 kunda yozuv yo'q.
- Dunyo voqealari: 2 348 kunda shu aniq yilda Vikipedia "shu kuni" yozuvi yo'q (to'plam tanlama, to'liq emas).
- Moda/ovqat/tibbiyot: 88 kalendar kunida yozuv yo'q (masalan 29-fevral va 20-iyun): faqat aniq kasblar saqlanadi, ziddiyatli sanali odamlar chiqarilgan.
- Bugungi kun (2026-12-07): kalendar, osmon, musiqa, epizodlar fayllari 2026-12-06 gacha yig'ilgan; bugun uchun yozuv hali yo'q. Jadvaldagi epizodlar "mos emas: 1" shu kun (xomda 10 epizod bor, saytda yo'q); 2024-05-10 takrori tuzatilgandan keyin boshqa nomuvofiqlik yo'q.

## Tekshirilmagan
- Brauzerda ko'rinish (DOM) va til tarjimasi; Vikipedia manifesti (sayt loyihasida) ; sayt loyihasidagi ~1100 ta fayl nusxasi repo bilan baytma-bayt tengligi; 100% aniqlik talab qilinmaydi va da'vo qilinmaydi.
