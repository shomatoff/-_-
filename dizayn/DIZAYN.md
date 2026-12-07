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
