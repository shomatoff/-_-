# Kun Kaliti — sayt dizayni (holat: 2026-12-07)

Asos o'zgarmaydi: foydalanuvchi tug'ilgan sanani kiritadi, sayt shu kunda nima bo'lganini o'yin ko'rinishida ko'rsatadi, kategoriyalar pullik (5–20 ming so'm), faqat haqiqiy va manbali ma'lumot, bo'shliqlar ochiq aytiladi.

## Dizayn joyi
Claude Design loyihasi: "Wireframe request", fayl `Kun Kaliti.dc.html` (3 sahifa).
https://claude.ai/design/p/6e0866d1-ccfd-4cfa-82bc-4bc9bf6b62c4?file=Kun+Kaliti.dc.html
**MUHIM:** Claude Design 14-dekabrda yopiladi va loyiha o'chirilishi mumkin. Loyihani yuklab olish yoki Claude'ga ko'chirish kerak (foydalanuvchi tasdig'i bilan; bu hali bajarilmagan).

## Hozirgi dizayn mazmuni
- Bosh sahifa: sarlavha "Tug'ilgan kuningda dunyoda nima bo'lgan?", forma: kun / oy / yil, vaqt (ixtiyoriy), tug'ilgan shahar, "Ko'rish" tugmasi. Izoh: "Sana qurilmangizda qoladi, serverga yuborilmaydi."
- Fon haqiqiy osmon: 5 000+ haqiqiy yulduz o'z koordinatasida, yulduz turkumlari chiziqlari, Oy (haqiqiy fazasi), Merkuriy, Venera, Mars, Yupiter, Saturn kiritilgan sana va soat bo'yicha o'rnida. Sana kiritilmasa bugungi osmon.
- Skroll: osmon ekliptika bo'ylab siljiydi (parallaks; sayyoralar yulduzlardan tezroq).
- Mavzular: Tun, Tong, Qum. Sozlamalar: parallax, density, twinkle, constellations.
- Soat bo'yicha atmosfera: Quyosh balandligi hisoblanadi; tunda qorong'u va yulduzli, kunduz ko'k, shafaqda to'q sariq.
- Shu kuni ob-havo: yomg'ir, qor, tuman, momaqaldiroq, shamol fonga ko'chadi (misol: 16.05.1997 Toshkent, yomg'irli, momaqaldiroqli). Ob-havo kartasida harorat, yog'in, shamol, hodisalar.
- "Shu kuni dunyoda" kartalari va 15 toifa kartalari: qamrov nishoni (Deyarli to'liq / Qisman / Kam / Manba yo'q), kun soni va manba nomi.

## G'oya (Notion 29-bo'lim): tug'ilgan joy va soat bo'yicha atmosfera
Sana, soat, manzil kiritiladi; manzil xaritada; sayt o'sha kun ob-havosi va kun/tun rejimiga o'tadi.
Halol cheklovlar: ob-havo faqat kunlik (soatlik yo'q), shuning uchun soat faqat kun/tunni belgilaydi; bulutlilik ma'lumotda yo'q; stansiya yo'q yoki 2026 bo'lsa "ma'lumot yo'q" yoziladi.

## Aniqlangan nomuvofiqliklar (2026-12-07 tekshiruv) va topshiriq
1. Ob-havo cheklovi "faqat Toshkent va Samarqand, 1980–2020" noto'g'ri edi. Haqiqat: O'zbekiston NOAA stansiyalari, 2000–2025 (2021–2025 da 47 stansiya; 2025 da faqat 236 kun; 2026 yo'q).
2. Moda va go'zallik, Ovqat, Tibbiyot kartalari "manba yo'q" deb turardi; endi Wikidata (CC0) ma'lumoti bor.
3. Burj/muchal/hijriy/oy fazasi bloki yo'q edi; endi data/kalendar_burj_muchal bor (burj chegara kunlarida soat bo'yicha to'g'ri burj tanlanadi).
4. Rasm siyosati: odamlarning fotosuratlari ishlatilmaydi; faqat o'zimiz chizgan belgilar yoki ochiq litsenziyali, muallifi yozilgan rasmlar.
Dizayn vositasiga shu topshiriq yuborildi va u o'zini tekshirib natijani yozishi so'ralgan (15.05.1997 02:00 Toshkent; Nukus; burj sinovlari 2026-03-20 12:00 Hut / 21:00 Hamal, 2020-03-20 07:00 Hut / 10:00 Hamal; 15 karta raqamlari; telefon ko'rinishi).

## Kechiktirilganlar (rejada)
To'lov (Payme), kalitchak/yetkazib berish, nikoh ilovasi, sayt va Telegram Mini App ishlab chiqish.

## Til tanlash (talab, 2026-12-07): O'zbekcha / Ruscha / Inglizcha
Mijoz saytda tilni tanlaydi; interfeys va ma'lumotlar tanlangan tilga mos chiqadi. Sayt o'zbek tilida yursa ham, masalan qo'shiq o'z asl nomi bilan, yoniga o'zbekcha nomi (bo'lsa) ko'rsatiladi.
Qoidalar (uydirma yo'q):
1. Interfeys matnlari (tugmalar, sarlavhalar, izohlar, cheklov xabarlari) uchala tilda yoziladi.
2. Har bir ma'lumot (qo'shiq, film, serial, o'yin, futbolchi, klub, voqea) uchun: ASL nom doim ko'rsatiladi; mahalliy nom faqat ishonchli manbada bor bo'lsa qo'shiladi.
3. Mahalliy nom manbalari: Wikidata yorliqlari (uz, ru, en; CC0), Vikipediya uz/ru/en sahifalari (CC BY-SA). Mashina tarjimasi bilan FAKT tarjima QILINMAYDI (xato xavfi).
4. Mahalliy nom topilmasa: asl nom + kichik belgi "tarjima mavjud emas" (tanlangan tilda). O'ylab topilmaydi.
5. Raqam, sana, oy va hafta kuni nomlari, burj, muchal, hijriy oy nomlari tanlangan tilda (hisoblangan, xato xavfi past).
6. Ma'lumot tuzilishi: har yozuvda `nom_asl`, `nom_uz`, `nom_ru`, `nom_en` (bo'sh bo'lishi mumkin) va `til_manba`.
Hozirgi holat: ma'lumot fayllarida asosan asl nomlar (asosan inglizcha/lotin); Vikipediya voqealari inglizcha. Ruscha/o'zbekcha nomlarni Wikidata/Vikipediyadan yig'ish alohida bosqich (rejada).

## Fon qarori (2026-12-07, mijoz fikri)
- Yomg'ir animatsiyasi, hamma narsaning ob-havo va soatga moslashishi yaxshi, saqlanadi.
- Yulduzli gradient fon "shablonga o'xshash va zerikarli" deb topildi. Talab: fon real, yorqin, yaltiroq (glossy), kamerada olingandek, ob-havo va soatga moslashadigan.
- QAROR: fonga tabiat FOTOSURATI QO'YILMAYDI (foto slot tizimi bekor qilindi, hech narsa yuklab olinmadi). O'rniga 4 ta fon varianti (A joriy, B, C, D) Tweaks panelidagi "Fon" tanlagichida: kod bilan chizilgan fotorealistik osmon (atmosfera sochilishi, hajmli bulutlar, nurlar, ufq qatlamlari, oynadagi yomg'ir tomchilari, bokeh, tuman). Mijoz variantlarni ko'rib, qaysi birini qilishni aytadi.
- Fotosuratlar (Wikimedia Commons, ochiq litsenziya, odamsiz) faqat ko'rish uchun namuna sifatida ko'rilgan, yuklab olinmagan. Kerak bo'lsa mijoz ruxsati bilan keyin olinadi.

## Yuklash qoidasi (mijoz talabi)
Har bir ish bajarilishi bilan darhol GitHub'ga va Notion'ga yuklanadi (kod, hisobot, o'zgarishlar), oxirigacha kutilmaydi.

## Dizayn manba kodi GitHub'da (2026-12-07 snapshot)
dizayn/claude_design_loyiha/: Kun-Kaliti.dc.html (asosiy sayt dizayni), Kun-Kaliti-Wireframes.dc.html, Messenger-Wireframes.dc.html, astronomy.browser.min.js (astronomy-engine, MIT), pasted-1796588123135-0.png (mijozning yuborgan eskizi), github.md, thumbnail.webp.
Bu snapshot dizayn vositasi ishlayotgan paytda olindi; dizayn oxirgi o'zgarishlardan keyin yana yangilanadi. Claude Design 14-dekabrda yopilgani uchun bu nusxa asosiy zaxira.

## Ulash va til: bajarilgan ish (2026-12-07, dizayn vositasi natijasi)
Dizayn vositasi (Claude Design) bajardi; quyida uning o'z hisoboti, mustaqil tekshirilmagan qismlari alohida belgilangan.

Ulandi: ob-havo 2000-2025 (oylik qismlar), seriallar va Koreya epizodlari, o'yinlar, Vikipediya "Shu kuni", klub futboli 1980 - 1993 iyun, futbol qismlari 1993-2025 (396 fayl, 33 yil x 12 oy, ro'yxat bo'yicha to'liq, 8 chaqiriqda ko'chirildi). Futbol kartasi terma jamoa, klub o'yinlari va shu kuni tug'ilgan futbolchilarni bitta ro'yxatga yig'adi, takrorlar chiqarib tashlanadi.
Til: UZ/RU/EN tugmalari sarlavhada, tanlov qurilmada saqlanadi. Interfeys, oy, hafta kuni, burj, muchal, hijriy oy, bayramlar, toifa tavsiflari tarjima qilingan. Qo'shiq, film, serial, o'yin, klub, futbolchi nomlari doim asl holida; mahalliy nom (nom_uz/nom_ru/nom_en) faqat ma'lumotda bo'lsa chiqadi, aks holda "tarjima mavjud emas". Hozir fayllarda mahalliy nom yo'q, belgi hamma joyda ko'rinadi.
Tozalash: tmp fayllar va takroriy qismlar o'chirildi, hisobotlar data/ ichiga ko'chirildi. Ildizda ~1100 ta ma'lumot fayli qoldi (sayt shu joydan o'qiydi; ko'chirish vaqt limitiga urilishi sababli qoldirildi).

Tekshiruvdan o'tdi (dizayn vositasi yozdi): 16.05.1997 02:00 Toshkent natijasi UZ/RU/EN da (quyosh -25, Savr/Telets/Taurus); 6 ta burj holati (2026-03-20 12:00 Hut, 21:00 Hamal; 2020-03-20 07:00 Hut, 10:00 Hamal; soatsiz "Hut yoki Hamal"); Nukus 20.06.2010 (stansiya 1 km); klub futboli 1990 = 52 o'yin; 375 px da gorizontal siljish yo'q; undefined/NaN yo'q. Futbol kartasi: 16.05.1997 = 7 o'yin va tug'ilgan futbolchilar; 15.03.2004 = 2 o'yin va 19 futbolchi.
Topilib tuzatildi: terma jamoa turnir nomi "undefined" chiqardi; o'yinlar kartasi bo'sh kunda noto'g'ri xabar berardi.

Ochiq qolgan:
- Rus va ingliz toifa tavsiflarini dizayn vositasi o'zi yozgan; ona tilida so'zlashuvchi o'qib chiqishi kerak.
- Ob-havo hodisalari so'zlari (yomg'ir, qor, tuman, momaqaldiroq, do'l) tarjimasi dizayn vositasida; bu nom emas, interfeys matni deb belgilangan.
- Aniq stansiya yo'q holati sinalmagan (hozirgi shaharlarning hammasi 120 km ichida stansiyaga ega).
- Mustaqil verifikator tekshiruvi tugamagan edi.
- Mahalliy nomlar (Wikidata/Vikipediya) hali yig'ilmagan.
- Mijoz fon variantini (A/B/C/D) tanlashi kutilmoqda.

## Natija sahifasi tuzilishi: yangi talab (2026-12-07, mijoz)
Hozirgi holat: sana kiritilgach hamma toifa matnli kartalar va jadvallar bilan birdan ochiladi. Mijoz buni xohlamaydi.
Talab:
1. Tepada sana sarlavhasi va qisqa ko'rsatkichlar: yashagan kun, burj, yilning N-kuni va faslning N-kuni (fasl kuni astronomik hisob, tengkunlik/kunburilish bo'yicha; sahifada qisqa izoh).
2. Undan keyin toifalar RO'YXATI (qator yoki tab): nomi, belgisi, shu sana uchun holati (Ma'lumot bor / Qisman / Ma'lumot yo'q) va bir satrli qisqa ko'rinish. To'liq jadval yo'q.
3. Qatorni bosganda toifa ichiga kiriladi: to'liq ma'lumot faqat shu yerda, orqaga tugmasi bor.
4. Ob-havo ichiga kirilganda sahifa darhol ob-havo kayfiyatiga o'tadi (yomg'ir, qor, tuman, ochiq, tun) va katta harorat chiqadi. Sovuq/issiq so'zi faqat gradusdan (0 va past = sovuq, 25 va yuqori = issiq). Bulutlilik ma'lumotda yo'q, shuning uchun "bulutli" deb yozilmaydi.
5. Narx: 15 toifadan 3-5 tasi bepul, qolgani pullik (5 000 yoki 10 000 so'm). Narxlar oxirida qo'yiladi. Hozir kodda TOIFA_NARX sozlamasi, vaqtincha bepul: Kalendar, Osmon, Ob-havo (mijoz o'zgartiradi). To'lov hozir ishlamaydi.
Dizayn vositasiga topshiriq yuborildi (2026-12-07); natijasi tekshirilgach shu yerga yoziladi.

### Natija sahifasi: bajarildi va tekshirildi (2026-12-07)
Dizayn vositasi yangi tuzilishni qurdi; men 16.05.2000 Toshkent bilan o'zim ochib tekshirdim.
- Tepada: sana, yashagan kun (9 701), burj (Savr), yilning 137-kuni (kabisa yili, 366 kun), faslning 58-kuni (bahor 20.03.2000 dan; fasllar astronomik, izoh sahifada).
- Toifalar ro'yxati: Bepul/Pullik belgisi, "Ma'lumot bor/Qisman" holati, bir satrli ko'rinish (Ob-havo +27 C; Musiqa 1. Maria Maria; Kino 1. Gladiator; Futbol: o'yinlar 0, tug'ilgan futbolchilar 13; O'yinlar 1; Seriallar: 0 premyera, 5 epizod). Jadvallar ro'yxatda chiqmaydi.
- Ob-havo ichiga kirilganda: katta "+27 C" va "issiq" so'zi, stansiya (Tashkent Islam Karimov Intl, 6 km), harorat 14.8...35 C, yog'in 0 mm. "Orqaga" tugmasi ishlaydi.
- Bepul: Kalendar, Osmon, Ob-havo (vaqtincha). TOIFA_NARX sozlamasi kodda; Tweaks'da "lockPaid" tanlagichi bor.
Tekshirilmadi: yomg'irli kun uchun ob-havo kayfiyati (fon animatsiyasi), lockPaid tanlagichi, 375 px, RU va EN ichki sahifalari (dizayn vositasi o'zi sinaganini yozgan, men ko'rmadim).
Qayd: ob-havo ikonkasi quyosh (yog'in 0 mm bo'lgani uchun), lekin bulutlilik ma'lumotda yo'q; ikonka "ochiq osmon" degani emas, faqat "yog'in yo'q" degani. Shuni aniqlashtirish mumkin.
Manba kodi GitHub'da yangilandi: commit 17146ca (Kun-Kaliti.dc.html 132 959 bayt).

### Ikkinchi tekshiruv va tuzatish (2026-12-07)
Tuzatildi: ob-havo belgisi endi yog'inga qarab chiqadi (yog'in yo'q = termometr, yomg'ir = soyabon, qor = qor parchasi, momaqaldiroq = chaqmoq, tuman = chiziqlar). Quyosh, oy va bulut belgisi olib tashlandi, chunki bulutlilik ma'lumotda yo'q. Harorat -1..+1 oralig'ida o'nlik bilan chiqadi (-0.4).
Dizayn vositasi tekshirib o'tdi: 16.05.1997 yomg'ir chizmasi ob-havo ichiga kirganda kuchayadi va "Orqaga" da qaytadi; 15.01.2005 Toshkent -0.4 C "sovuq" va qor belgisi; 20.01.2008 -11 C; lockPaid yoqilganda "qulflangan" yozuvi va "To'lov hali ishlamaydi" izohi, o'chirilganda hammasi ochiq; fon A/B/C/D da matn kontrasti o'lchandi.
Topilgan nuqson: yomg'ir, tuman, shafaq va quyosh yaqinida panel orqasida kontrast 1.8-3.5:1 chiqdi; panellar to'qroq qilindi (shaffoflik 0.52 -> 0.74, kartalar 0.72 -> 0.85). O'zgartirishdan keyin qayta o'lchanmagan.
Men tekshirdim: 16.05.2000 ro'yxatda Ob-havo qatori termometr va +27 C bilan chiqdi; ruscha sahifada tepa, ko'rsatkichlar, ro'yxat va Musiqa ichi tarjima qilingan, "перевод отсутствует" belgisi o'z joyida.
Tekshirilmadi: 375 px kenglik (belgi va panel o'zgarishlaridan keyin), inglizcha ichki sahifalar, ruscha Kino va Futbol ichi, panellarning yangi to'qligi ko'z bilan, lockPaid detal belgisi. Dizayn vositasi foydalanish limitiga (91%) yetib to'xtadi; limit 16:30 da tiklanadi.
Manba kodi GitHub'da yangilandi (Kun-Kaliti.dc.html 134 311 bayt).


## Kun-ma-kun tekshiruv (2000-01-01 .. 2026-12-07)
9 838 kun, 11 toifa. Skript `skriptlar/tekshir_hamma_kunlar.py`, hisobot `dizayn/HISOBOT_KUNMA_KUN_TEKSHIRUV.md`, natija `data/tekshiruv/natija_2000_2026.json`.
Natija: tekshirilgan yozuvlarning hech birida sanaga mos kelmaslik topilmadi (kalendar, osmon, musiqa, seriallar, epizodlar, ob-havo 2021-2025 xom NOAA bilan, dunyo voqealari xom Vikipediya bilan), lekin 3 ta haqiqiy muammo topildi: (1) o'yinlar 2026-10/11 bo'lak fayllari saytda yuklanmaydi (61 kun), (2) Wikidata'da 135 odamning tug'ilgan sanasi ziddiyatli edi, endi chiqarilgan, (3) epizodlar 2024-05-10 da bitta takror. Ochiq bo'shliqlar hisobotda ro'yxat qilingan.

## Claude lavhasi "Kun Kaliti" (8-dekabr 2026): haqiqiy qilish
Nusxa: `dizayn/claude_lavha/` (6 artboard + canvas.json).
- Bosh sahifa: boshqa suhbatdagi tahrirda 15 toifa ro'yxati (`rows`) o'chib, sahifa xato berardi. Tiklandi; toifalar kataklar (grid) ko'rinishida qoladi.
- Natija va Telefon: "Dunyo voqealari" qatorida 2011-yilgi STS-134 yozilgan edi. 2000-05-16 uchun haqiqiy yozuv bilan almashtirildi: shu yili tug'ilgan Luis García Jr. (Vikipediya), voqea yozuvi yo'q.
- Namunaviy tug'ilgan vaqt 02:00 (Toshkent) qilindi: globus, fon osmoni va matn bir xil vaqtga mos. Osmon kartasi: Oy 94% (02:00), quyosh 05:03 dan 19:35 gacha, Toshkent (astronomy-engine).
- Osmon foni: tasodifiy yulduzlar, qo'lda chizilgan Sut yo'li va tasodifiy meteorlar olib tashlandi. O'rniga: XHIP (Hipparcos) katalogidagi 2 851 yulduz (kattaligi ≤5,5; d3-celestial, BSD-3), Vieira Sut yo'li konturi, sana/vaqt/joy bo'yicha yulduz vaqti va presessiya bilan hisoblanadi. Oy o'rni va fazasi astronomy-engine bilan (16.05.2000 02:00 Toshkent: balandlik 23°, azimut 238°). Planetalar o'sha paytda ufqdan pastda, shuning uchun ko'rinmaydi.
- Ochiq cheklovlar: Oy diski ko'rinish uchun 7 marta kattalashtirilgan; Oy relyefi fotosurat emas, dengizlar (maria) koordinatalari bo'yicha chizilgan; boshqa sana uchun Oy hali chizilmaydi (faqat yulduzlar); kunduzgi osmondagi Quyosh joyi hali hisoblanmagan.

### Davomi (8-dekabr, 00:40)
- Osmon komponenti endi Quyosh va Oy o'rnini istalgan sana, vaqt va joy uchun o'zi hisoblaydi (Meeus qatorlari, `skriptlar/osmon_quyosh_oy_hisobi.js`). astronomy-engine bilan 5 ta sanada solishtirildi: ufqdan yuqorida farq 0,1° dan kam.
- Osmon turi (kun/tun) Quyosh balandligidan tanlanadi: -4° dan past bo'lsa tun. Kunduzgi Quyosh haqiqiy joyida chiziladi, ufqqa yaqinda to'q sariq.
- Ob-havo sahifasi fonida 16.05.2000 soat 12:00 (Toshkent) Quyoshi: balandligi 67°, shu sababli kadrdan yuqorida (sahifada yozilgan).
- Claude Design: o'yinlar bo'laklari (2026-10/11) yuklagichga ulandi, yangilangan Wikidata va epizod fayllari almashtirildi, uz/ru/en nomlar ulandi. Brauzer tekshiruvi qayta so'raldi (natija kutilmoqda).
- Men o'zim sinadim (Claude Design preview, RU, 15.11.2026, Toshkent): O'yinlar 88 ta (repo: 11ab bo'lagida 88), Kalendar Chayon · Ot, Oy o'sayotgan o'roq 30%, Musiqa №1 Choosin' Texas (Ella Langley), Seriallar 6 premyera / 8 epizod, Futbol 11 o'yin. Hammasi repo bilan mos. Ob-havo va Kino "ma'lumot yo'q" deydi, bu ham to'g'ri (2026 NOAA yo'q, kassa 2025-01-04 dan keyin yo'q).
- Hali tekshirilmagan: 375 px, RU/EN nomlar, termometr belgisi, kontrast (dizayn vositasining brauzeri ochilmadi, verifikatorda).
- Natija va Telefon: toifalar ro'yxat o'rniga kataklarda (bosh sahifadagi kabi). Ob-havo katagi ochiladi. 'Yashagan kun' har kuni o'zi hisoblanadi (8-dekabr 2026: 9 702).
- Kompyuter qotishi tuzatildi: Osmon doimiy animatsiyasiz (faqat aylantirishda chiziladi), Sut yo'li blur filtri o'rniga kichik canvas, piksel zichligi 1; Globus ekranda ko'rinmasa chizilmaydi, puls sekundiga 12 marta, o'lcham 640 px gacha. Sinov: osmon 0,09 s da chiziladi, keyin protsessor bo'sh.
- Ob-havo lavhasi kun hodisasiga qarab o'zgaradigan qilindi (8-dekabr 2026, 01:10): ObHavo.dc.html. 7 ta haqiqiy namuna kun (NOAA GSOD, Toshkent): 16.05.2000 issiq, 24.10.2009 mo'tadil, 26.05.2010 yomg'ir, 18.06.2010 yomg'ir va momaqaldiroq, 09.02.2008 qor, 24.12.2008 tuman, 05.02.2009 yomg'ir, qor va do'l. Fon, urg'u rangi, katta so'z, qoida matni, termometr shkalasi, yog'in qatori va "Nimalar ma'lumotda yo'q" matni tanlangan kunga qarab o'zgaradi. Animatsiya faqat qayd etilgan hodisa bo'yicha (tomchi, qor, tuman, chaqmoq), zichligi o'lchangan yog'in miqdoriga qarab taxminiy. Bulutlilik ma'lumotda yo'q, shuning uchun "bulutli" deb yozilmaydi. Hodisali kunlarda Quyosh chizilmaydi. prefers-reduced-motion hurmat qilinadi. Tabiat suratlari yo'q, faqat gradient.
