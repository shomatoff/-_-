// Kun Kaliti: Telegram bot (Cloudflare Workers, webhook). 1-versiya: kalendar va ob-havo.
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
  return { y, mo, d, key: `${y}-${String(mo).padStart(2, '0')}-${String(d).padStart(2, '0')}` };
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
  out.push("\nBoshqa toifalar (musiqa, kino, seriallar va boshqalar) keyingi versiyada. Ma'lumotda bo'shliqlar bo'lishi mumkin, 100% to'liqlik va'da qilinmaydi.");
  return out.join('\n');
}

export default {
  async fetch(req, env) {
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
