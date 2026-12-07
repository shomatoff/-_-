import fs from 'fs';
import w, { answer, parseDate, isAdmin, hasAccess } from './worker.js';
const env = { fetchImpl: async (u) => { const p = '../data/' + u.split('/data/')[1]; return fs.existsSync(p) ? { ok: true, json: async () => JSON.parse(fs.readFileSync(p)) } : { ok: false }; } };
for (const s of ['16.05.2000', '2010-06-18', '31.02.2000', '01.01.2025', '1.1.1890', 'salom']) {
  const d = parseDate(s); console.log('>>', s, d ? '' : '(sana emas)'); if (d) console.log(await answer(env, d)); }
const r = await w.fetch(new Request('https://x', { method: 'POST', body: JSON.stringify({ message: { chat: { id: 1 }, text: '/start' } }) }), env);
console.log(await r.text());
console.log('admin:', isAdmin({}, 877412655), isAdmin({}, 1), isAdmin({ ADMIN_IDS: '5' }, 5), 'kirish:', hasAccess({}, 877412655, 'musiqa'), hasAccess({}, 1, 'musiqa'));
const r2 = await w.fetch(new Request('https://x', { method: 'POST', body: JSON.stringify({ message: { chat: { id: 877412655 }, from: { id: 877412655 }, text: '/id' } }) }), env);
console.log(await r2.text());
