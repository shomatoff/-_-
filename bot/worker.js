// Kun Kaliti: Telegram bot (Cloudflare Workers, webhook) + sayt uchun JSON API. 3-versiya: 15 toifaning hammasi.
// Faqat tayyor fayllardagi ma'lumot; yozuv bo'lmasa, ochiq aytadi. Hech narsa o'ylab topilmaydi.
const KAL = [1900, 2026], OBH = [1980, 2020];
const MONTHS = ['yanvar','fevral','mart','aprel','may','iyun','iyul','avgust','sentabr','oktabr','noyabr','dekabr'];

// Admin Telegram ID lar: barcha toifalar doim bepul. Qo'shimcha: env.ADMIN_IDS (vergul bilan).
const ADMINS = ['877412655'];
export function isAdmin(env, id) { return [...ADMINS, ...String(env.ADMIN_IDS || '').split(',').map(x => x.trim()).filter(Boolean)].includes(String(id)); }
// Toifaga kirish huquqi. To'lov hali yo'q: hozir hamma toifa ochiq. To'lov qo'shilganda pullik toifalar shu yerda yopiladi, admin esa har doim ochiq.
export function hasAccess(env, userId, category) { if (isAdmin(env, userId)) return true; return !PAID.includes(category); }
const PAID = [];

export function parseDate(text) {
  const m = String(text || '').trim().match(/^(\d{1,2})[./-](\d{1,2})[./-](\d{4})$/) ||
            String(text || '').trim().match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/);
  if (!m) return null;
  let d, mo, y;
  if (m[1].length === 4) { y = +m[1]; mo = +m[2]; d = +m[3]; } else { d = +m[1]; mo = +m[2]; y = +m[3]; }
  const t = new Date(Date.UTC(y, mo - 1, d));
  if (t.getUTCFullYear() !== y || t.getUTCMonth() !== mo - 1 || t.getUTCDate() !== d) return null;
  return { y, mo, d, key: `${y}-${String(mo).padStart(2, '0')}-${String(d).padStart(2, '0')}`, mmdd: `${String(mo).padStart(2, '0')}-${String(d).padStart(2, '0')}` };
}

const num = (v) => String(v).replace('.', ',');
const sign = (v) => (v > 0 ? '+' : v < 0 ? '−' : '') + num(Math.abs(v).toFixed(1));

async function load(env, path) {
  const base = env.DATA_BASE || 'https://raw.githubusercontent.com/shomatoff/-_-/malumot/data';
  const headers = env.GITHUB_TOKEN ? { Authorization: `token ${env.GITHUB_TOKEN}` } : {};
  const r = await (env.fetchImpl || fetch)(`${base}/${path}`, { headers });
  if (!r.ok) return null;
  return r.json();
}

// ----- Har bir toifa uchun: fayldan o'qib, qisqa va aniq natija qaytaradi. "bor:false" + "sabab" — haqiqiy holat, o'ylab topilmaydi. -----

async function catOsmon(env, dt) {
  const RANGE = [2000, 2026];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const o = (await load(env, `osmon_musiqa/A_${dt.y}.json`))?.[dt.key]?.osmon;
  if (!o) return { bor: false, sabab: "bu sana uchun yozuv topilmadi" };
  return {
    bor: true, shahar: o.shahar, oy_fazasi: o.oy_fazasi, oy_yoritilgan_foiz: o.oy_yoritilgan_foiz,
    quyosh_chiqishi: o.quyosh_chiqishi, quyosh_botishi: o.quyosh_botishi, kun_uzunligi_daqiqa: o.kun_uzunligi_daqiqa,
    manba: o.manba || "astronomy-engine (hisoblangan, kuzatuv emas)"
  };
}

async function catMusiqa(env, dt) {
  const RANGE = [2000, 2026];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const m = (await load(env, `osmon_musiqa/A_${dt.y}.json`))?.[dt.key]?.musiqa;
  if (!m || !m.top10?.length) return { bor: false, sabab: "bu sana uchun jadval yozuvi topilmadi" };
  const t1 = m.top10[0];
  return { bor: true, jadval: m.jadval, jadval_sanasi: m.jadval_sanasi, top1_qoshiq: t1["qo'shiq"], top1_ijrochi: t1.ijrochi, manba: m.manba };
}

async function catKino(env, dt) {
  const RANGE = [2000, 2025];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const k = (await load(env, `kino/kino_${dt.y}.json`))?.[dt.key];
  const list = k?.kino_amerika;
  if (!list?.length) return { bor: false, sabab: "bu sana uchun yozuv topilmadi" };
  const t1 = list[0];
  return { bor: true, top1_film: t1.film, top1_tushum_usd: t1.kunlik_tushum_usd, kinoteatrlar: t1.kinoteatrlar, manba: k.manba };
}

async function catSeriallar(env, dt) {
  const RANGE = [1922, 2027];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const s = (await load(env, `seriallar_tvmaze/seriallar_${dt.y}.json`))?.[dt.key];
  if (!s?.jami) return { bor: false, sabab: "bu kuni efirga chiqqan epizod yozuvi topilmadi" };
  const t1 = s.seriallar?.[0];
  return { bor: true, jami: s.jami, misol_nomi: t1?.nomi, misol_kanal: t1?.kanal, manba: s.manba };
}

async function catOyinlar(env, dt) {
  const RANGE = [1971, 2015];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const o = (await load(env, `oyinlar/oyinlar_${dt.y}.json`))?.[dt.key];
  const steam = o?.["o'yinlar"]?.pc_steam;
  if (!steam?.length) return { bor: false, sabab: "bu kuni chiqqan o'yin yozuvi topilmadi" };
  return { bor: true, jami: o.jami, misol_nomi: steam[0].nomi, manba: o.manba?.pc_steam || "Steam/GOG jamlanmasi" };
}

async function catJangSporti(env, dt) {
  const RANGE = [1994, 2026];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q (faqat UFC)` };
  const f = await load(env, `jang_sporti/jang_sporti_ufc_${dt.y}.json`);
  const list = f?.kunlar?.[dt.key];
  if (!list?.length) return { bor: false, sabab: "bu kuni UFC yozuvi topilmadi" };
  const ev = list[0];
  const top = ev.janglar?.[0];
  return { bor: true, musobaqa: ev.musobaqa, joy: ev.joy, bosh_jang: top ? `${top.golib} g'olib (${top.magliub} ustidan, ${top.usul})` : null, manba: f.manba };
}

async function catAvtomobillar(env, dt) {
  const RANGE = [1896, 2026];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q (faqat Formula 1)` };
  const a = (await load(env, `avtomobillar/avto_F1_${dt.y}.json`))?.[dt.key];
  if (!a) return { bor: false, sabab: "bu sana uchun yozuv topilmadi" };
  const hasRace = a.poygalar?.length, tug = a["tug'ilgan_haydovchilar"]?.length, vaf = a["vafot_etgan_haydovchilar"]?.length;
  if (!hasRace && !tug && !vaf) return { bor: false, sabab: "bu kuni F1 poygasi yoki haydovchi voqeasi yo'q" };
  const r0 = a.poygalar?.[0];
  return {
    bor: true, poygalar_soni: a.poygalar?.length || 0, poyga_nomi: r0?.nomi || null, golib: r0?.["g'olib"] || null, golib_jamoa: r0?.["g'olib_jamoa"] || null,
    tugilgan_haydovchilar_soni: tug || 0, vafot_etgan_haydovchilar_soni: vaf || 0, manba: a.manba || "F1DB, CC BY 4.0"
  };
}

async function catTexnologiya(env, dt) {
  const RANGE = [1980, 2026];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const t = (await load(env, `texnologiya/texnologiya_${dt.y}.json`))?.[dt.key];
  const rel = t?.texnologiya_relizlari;
  if (!rel?.length) return { bor: false, sabab: "bu kuni reliz yozuvi topilmadi" };
  return { bor: true, relizlar: rel.map(r => `${r.loyiha} ${r.versiya}`), manba: "GitHub reliz sanalari (git teglari)" };
}

async function catFutbol(env, dt) {
  // 1980-1992: data/futbol/futbol_<y>.json ({oyinlar, tugilgan_futbolchilar}); 2000-2026: osmon_musiqa/B_futbol_<y>.json ({futbol:{oyinlar}})
  if (dt.y >= 1980 && dt.y <= 1992) {
    const f = (await load(env, `futbol/futbol_${dt.y}.json`))?.[dt.key];
    const oy = f?.oyinlar, tug = f?.tugilgan_futbolchilar;
    if (!oy?.length && !tug?.length) return { bor: false, sabab: "bu kuni futbol yozuvi topilmadi" };
    const m0 = oy?.[0];
    return {
      bor: true, oyinlar_soni: oy?.length || 0, misol: m0 ? `${m0.uy} ${m0.hisob} ${m0.mehmon}` : null,
      tugilgan_futbolchilar_soni: tug?.length || 0, manba: "openfootball / footballcsv, Transfermarkt"
    };
  }
  if (dt.y >= 2000 && dt.y <= 2026) {
    const f = (await load(env, `osmon_musiqa/B_futbol_${dt.y}.json`))?.[dt.key]?.futbol;
    const oy = f?.oyinlar;
    if (!oy?.length) return { bor: false, sabab: "bu kuni yirik futbol o'yini yozuvi topilmadi" };
    const m0 = oy[0];
    return { bor: true, oyinlar_soni: oy.length, misol: `${m0.uy} ${m0.hisob} ${m0.mehmon}` + (m0.turnir ? ` (${m0.turnir})` : ''), manba: "football-data / Soccerverse" };
  }
  return { bor: false, sabab: "1980–1992 va 2000–2026 yillar uchun bor, bu yil uchun hozircha yo'q" };
}

// Asl matn inglizcha (Wikipedia "On this day"); avtomatik o'zbekchaga tarjima qilinadi (bepul, token kerak emas).
// Avval Google tarjima (ochiq, tokensiz), ishlamasa MyMemory, ikkisi ham ishlamasa — asl inglizcha matn qoladi
// (hech narsa o'ylab topilmaydi, faqat avtomatik tarjima urinilgan).
async function tryGoogle(env, text) {
  const r = await (env.fetchImpl || fetch)(`https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=uz&dt=t&q=${encodeURIComponent(text)}`);
  if (!r.ok) return null;
  const j = await r.json();
  const t = Array.isArray(j?.[0]) ? j[0].map(seg => seg?.[0] || '').join('') : null;
  return t || null;
}
async function tryMyMemory(env, text) {
  const r = await (env.fetchImpl || fetch)(`https://api.mymemory.translated.net/get?q=${encodeURIComponent(text)}&langpair=en|uz`);
  if (!r.ok) return null;
  const j = await r.json();
  const t = j?.responseData?.translatedText;
  return (t && !/MYMEMORY WARNING|NO QUERY SPECIFIED/i.test(t)) ? t : null;
}
// Ikkala bepul tarjima xizmati ham ba'zida vaqtincha ishlamay qoladi (ulashilgan IP, kvota) — shu uchun har biri 2 marta
// urinib ko'riladi. Hammasi ishlamasa, asl inglizcha matn qoladi (hech narsa o'ylab topilmaydi).
async function translateUz(env, text) {
  if (!text) return text;
  for (const fn of [tryGoogle, tryGoogle, tryMyMemory, tryMyMemory]) {
    try {
      const t = await fn(env, text);
      if (t) return t;
    } catch {}
  }
  return text;
}

async function catDunyoVoqealari(env, dt) {
  const RANGE = [1900, 2026];
  if (dt.y < RANGE[0] || dt.y > RANGE[1]) return { bor: false, sabab: `${RANGE[0]}–${RANGE[1]} yillar uchun bor, bu yil uchun yo'q` };
  const v = (await load(env, `vikipediya_shu_kuni/aniq_sana_${dt.y}.json`))?.[dt.key];
  if (!v) return { bor: false, sabab: "bu sana uchun yozuv topilmadi" };
  const pick = (arr) => (arr || []).slice(0, 2).map(x => x.t);
  const hodEn = pick(v.hodisalar), tugEn = pick(v["tug'ilganlar"]), vafEn = pick(v["vafot_etganlar"]);
  if (!hodEn.length && !tugEn.length && !vafEn.length) return { bor: false, sabab: "bu sana uchun yozuv topilmadi" };
  const [hod, tug, vaf] = await Promise.all([
    Promise.all(hodEn.map(t => translateUz(env, t))),
    Promise.all(tugEn.map(t => translateUz(env, t))),
    Promise.all(vafEn.map(t => translateUz(env, t)))
  ]);
  return {
    bor: true, hodisalar: hod, tugilganlar: tug, vafot_etganlar: vaf,
    manba: (v.manba || "Wikipedia 'On this day', CC BY-SA 4.0") + " — asl matn inglizcha, avtomatik tarjima qilingan (MyMemory)"
  };
}

async function catMOT(env, dt, field, label) {
  // Moda / Ovqat / Tibbiyot: kalendar kuni bo'yicha (yilidan qat'iy nazar) — Wikidata tug'ilganlar ro'yxati.
  const mo = (await load(env, `moda_ovqat_tibbiyot_wikidata/moda_ovqat_tibbiyot_${dt.mmdd.slice(0, 2)}.json`))?.kunlar?.[dt.mmdd];
  const obj = mo?.[field];
  const list = obj?.["tug'ilganlar"];
  if (!list?.length) return { bor: false, sabab: "bu kalendar kuni uchun yozuv topilmadi" };
  return {
    bor: true, yil_shart_emas: true,
    tugilganlar: list.slice(0, 3).map(x => `${x.nomi} (${x.yil})`),
    manba: "Wikidata, CC0 — kalendar kuni bo'yicha (yil farqi hisobga olinmaydi)"
  };
}

export async function answer(env, dt) {
  const head = `${dt.d}-${MONTHS[dt.mo - 1]} ${dt.y}`;
  const out = [head];
  if (dt.y >= KAL[0] && dt.y <= KAL[1]) {
    const k = (await load(env, `kalendar_burj_muchal/kalendar_${dt.y}.json`))?.[dt.key];
    if (k) {
      out.push(`\nKalendar: ${k.hafta_kuni}. Burj: ${k.burj_uzbekcha} (${k.burj}). Xitoy yili: ${k.muchal}, ${k.element}. Hijriy: ${k.hijriy.matn_uz}.`);
      out.push(`Oy: ${k.oy_fazasi}, ${k.oy_yoritilgan_foiz}% yoritilgan. (Hisoblangan, kuzatuv emas.)`);
    } else out.push("\nKalendar: bu sana uchun yozuv topilmadi.");
  } else out.push(`\nKalendar: ${KAL[0]}–${KAL[1]} yillar uchun bor, bu yil uchun yo'q.`);
  if (dt.y >= OBH[0] && dt.y <= OBH[1]) {
    const t = (await load(env, `obhavo_toshkent_samarqand/obhavo_${dt.y}.json`))?.[dt.key]?.obhavo?.Toshkent;
    if (t && t["o'rtacha_C"] != null) {
      const ev = t.hodisalar?.length ? ` Qayd etilgan: ${t.hodisalar.join(', ')}.` : '';
      out.push(`\nOb-havo (Toshkent): o'rtacha ${sign(t["o'rtacha_C"])} °C, ${sign(t.min_C)} dan ${sign(t.maks_C)} °C gacha, yog'in ${num(t.yogin_mm)} mm.${ev}`);
      out.push('Manba: NOAA GSOD. Bulutlilik ma\'lumotda yo\'q.');
    } else out.push("\nOb-havo: bu sana uchun stansiya yozuvi topilmadi.");
  } else out.push(`\nOb-havo: ${OBH[0]}–${OBH[1]} yillar uchun bor, bu yil uchun hozircha yo'q.`);
  out.push("\nSaytda (Mini App) yana 13 ta toifa bor: osmon, musiqa, kino, seriallar, o'yinlar, futbol, jang sporti, avtomobillar, texnologiya, dunyo voqealari, moda, ovqat, tibbiyot.");
  out.push("Ma'lumotda bo'shliqlar bo'lishi mumkin, 100% to'liqlik va'da qilinmaydi.");
  return out.join('\n');
}

// Sayt uchun: shu kunning hammasi strukturali JSON. Faqat haqiqiy tayyor fayllardagi maydonlar; hech narsa o'ylab topilmaydi.
export async function answerJson(env, dt) {
  const head = `${dt.d}-${MONTHS[dt.mo - 1]} ${dt.y}`;
  const res = { sana: head, kalendar: { bor: false }, obhavo: { bor: false } };
  if (dt.y >= KAL[0] && dt.y <= KAL[1]) {
    const k = (await load(env, `kalendar_burj_muchal/kalendar_${dt.y}.json`))?.[dt.key];
    if (k) res.kalendar = {
      bor: true,
      hafta_kuni: k.hafta_kuni, burj: k.burj, burj_uzbekcha: k.burj_uzbekcha,
      muchal: k.muchal, element: k.element, hijriy: k.hijriy.matn_uz,
      oy_fazasi: k.oy_fazasi, oy_yoritilgan_foiz: k.oy_yoritilgan_foiz,
      manba: "Hisoblangan: astronomy-engine, hijridate (Umm al-Qura); kuzatuv emas"
    };
    else res.kalendar = { bor: false, sabab: "bu sana uchun yozuv topilmadi" };
  } else res.kalendar = { bor: false, sabab: `${KAL[0]}–${KAL[1]} yillar uchun bor, bu yil uchun yo'q` };
  if (dt.y >= OBH[0] && dt.y <= OBH[1]) {
    const t = (await load(env, `obhavo_toshkent_samarqand/obhavo_${dt.y}.json`))?.[dt.key]?.obhavo?.Toshkent;
    if (t && t["o'rtacha_C"] != null) res.obhavo = {
      bor: true, ortacha_c: t["o'rtacha_C"], min_c: t.min_C, maks_c: t.maks_C,
      yogin_mm: t.yogin_mm, shamol_tugun: t.shamol_tugun, hodisalar: t.hodisalar || [],
      manba: "NOAA GSOD, Toshkent stansiyasi. Bulutlilik ma'lumotda yo'q."
    };
    else res.obhavo = { bor: false, sabab: "bu sana uchun stansiya yozuvi topilmadi" };
  } else res.obhavo = { bor: false, sabab: `${OBH[0]}–${OBH[1]} yillar uchun bor, bu yil uchun hozircha yo'q` };

  const [osmon, musiqa, kino, seriallar, oyinlar, jang_sporti, avtomobillar, texnologiya, futbol, dunyo_voqealari, moda, ovqat, tibbiyot] = await Promise.all([
    catOsmon(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catMusiqa(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catKino(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catSeriallar(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catOyinlar(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catJangSporti(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catAvtomobillar(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catTexnologiya(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catFutbol(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catDunyoVoqealari(env, dt).catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catMOT(env, dt, 'moda', 'Moda').catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catMOT(env, dt, 'ovqat', 'Ovqat').catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' })),
    catMOT(env, dt, 'tibbiyot', 'Tibbiyot').catch(() => ({ bor: false, sabab: 'xatolik yuz berdi' }))
  ]);
  Object.assign(res, { osmon, musiqa, kino, seriallar, oyinlar, jang_sporti, avtomobillar, texnologiya, futbol, dunyo_voqealari, moda, ovqat, tibbiyot });
  return res;
}

const CORS = { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'GET, OPTIONS' };

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS' && url.pathname === '/api') return new Response(null, { headers: CORS });
    if (req.method === 'GET' && url.pathname === '/api') {
      const dt = parseDate(url.searchParams.get('date') || '');
      if (!dt) return new Response(JSON.stringify({ xato: "sana noto'g'ri, masalan ?date=2000-05-16" }), { status: 400, headers: { 'content-type': 'application/json', ...CORS } });
      const j = await answerJson(env, dt);
      return new Response(JSON.stringify(j), { headers: { 'content-type': 'application/json', ...CORS } });
    }
    if (req.method !== 'POST') return new Response('Kun Kaliti bot');
    if (env.WEBHOOK_SECRET && req.headers.get('X-Telegram-Bot-Api-Secret-Token') !== env.WEBHOOK_SECRET)
      return new Response('forbidden', { status: 403 });
    const u = await req.json().catch(() => null);
    const msg = u?.message;
    if (!msg?.chat) return new Response('ok');
    const text = (msg.text || '').trim();
    let reply;
    if (text.startsWith('/id')) reply = `Sizning ID: ${msg.from?.id}` + (isAdmin(env, msg.from?.id) ? '\nAdmin: barcha toifalar bepul.' : '');
    else if (text.startsWith('/start') || text.startsWith('/help'))
      reply = "Salom! Tug'ilgan yoki istalgan sanani yuboring, masalan: 16.05.2000\nShu kunning kalendari va ob-havosini (Toshkent) ko'rsataman.";
    else {
      const dt = parseDate(text);
      reply = dt ? await answer(env, dt) : "Sanani shunday yozing: 16.05.2000";
    }
    return new Response(JSON.stringify({ method: 'sendMessage', chat_id: msg.chat.id, text: reply }), { headers: { 'content-type': 'application/json' } });
  }
};
