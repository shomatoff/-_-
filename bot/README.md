# Kun Kaliti: Telegram bot (1-versiya)

Cloudflare Workers, webhook. Ma'lumot GitHub'dagi tayyor fayllardan o'qiladi (repo endi ommaviy, token shart emas). Hozir: kalendar (1900–2026) va Toshkent ob-havosi (1980–2020). Boshqa toifalar keyin.

## Mahalliy sinov
`node test_local.mjs` (ma'lumotni ../data dan o'qiydi, tarmoq kerak emas).

## Ishga tushirish uchun qadamlar (egasi bajaradi, karta kerak emas)
1. Telegram'da @BotFather orqali bot yarating, tokenni oling.
2. Cloudflare'da bepul akkaunt oching, `npx wrangler login`.
3. Maxfiy qiymatlar: `npx wrangler secret put BOT_TOKEN`, `WEBHOOK_SECRET` (o'zingiz o'ylab toping), `GITHUB_TOKEN` (repo shaxsiy bo'lgani uchun: faqat o'qish ruxsati).
4. `npx wrangler deploy`.
5. Webhook: `https://api.telegram.org/bot<TOKEN>/setWebhook?url=<worker manzili>&secret_token=<WEBHOOK_SECRET>`.

Tokenlar hech qachon repoga yozilmaydi.

## Sayt (Mini App)
Haqiqiy sayt Cloudflare Pages'da joylandi: https://kun-kaliti-sayt.pages.dev
Worker'dagi /api endpoint'dan foydalanadi. Telegram Mini App sifatida BotFather'ning Menu Button sozlamasi orqali ulanadi (token kerak emas, foydalanuvchi o'zi Telegram ilovasida bajaradi).
