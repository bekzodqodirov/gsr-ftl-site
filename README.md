# GSR FTL — ftl.gsrlogistics.uz

GSR Logistics'ning katta yuklar yo'nalishi sayti: Xitoydan O'zbekistonga butun fura (FTL), to'liq temir yo'l konteyneri va 200 kg dan katta avia.

- Tillar: o'zbekcha (9 sahifa), ruscha (9 sahifa), inglizcha va xitoycha (bittadan sahifa).
- Sayt statik: hech qanday server, baza yoki to'lov kerak emas. Narx so'rash formasi Telegram'ni tayyor xabar bilan ochadi, sayt hech narsa saqlamaydi.
- Tayyor sayt `docs/` papkasida. GitHub Pages shu papkani ko'rsatadi.

## Faktlar qayerda

Barcha raqamlar va kontaktlar bitta joyda: `src/config.py` (narxlar, sig'im, bepul kunlar, telefon, Telegram, manzil). Matnlar: `src/text_uz.py`, `text_ru.py`, `text_en.py`, `text_zh.py`.

Hozir saytda fura narxi "KP'da" (taklifda) deb turibdi. "Dan" narxlar kelganda `config.py` dagi `FTL_PRICES` ni to'ldiring: kalkulyator va matnlar o'zi yangilanadi.

## Qayta yig'ish

```
cd src
python3 build.py            # docs/ ga yozadi, ulashish rasmlari bilan (Google Chrome kerak)
python3 build.py --no-og    # rasmlarsiz, tez tekshirish uchun
python3 build.py --preview  # preview/ ga, faylni brauzerda ochib ko'rish uchun
```

Kerak: Python 3.10+, Pillow (`pip install pillow`), ulashish rasmlari uchun Google Chrome.

## Joylash (GitHub Pages)

1. GitHub'da **ochiq (public)** repo: `bekzodqodirov/gsr-ftl-site`.
2. Shu papkani `main` branch'ga push qilish.
3. Repo → Settings → Pages: Source "Deploy from a branch", branch `main`, papka `/docs`.
4. DNS (gsrlogistics.uz domeni turgan joyda) yangi yozuv:

   | Turi | Nomi | Qiymati |
   |---|---|---|
   | CNAME | `ftl` | `bekzodqodirov.github.io` |

5. DNS ishlagach (odatda 10 daqiqa – bir necha soat): Settings → Pages → Custom domain `ftl.gsrlogistics.uz`, keyin "Enforce HTTPS".

## Qidiruv tizimlari

- Google Search Console: `https://ftl.gsrlogistics.uz` ni qo'shish, `sitemap.xml` yuborish.
- Yandex Webmaster: shu sayt va `sitemap.xml`.
- Bing Webmaster va IndexNow: kalit fayli saytda bor (`/<kalit>.txt`, kalit `build.py` chiqishida yoziladi).
- AI yordamchilar uchun: `llms.txt`, `llms-full.txt`, `robots.txt` (AI botlariga ruxsat), har sahifada JSON-LD (Organization, LocalBusiness, Service, FAQPage, HowTo, BreadcrumbList).

## Tekshiruv (15.12.2026)

- 20 sahifa: buzilgan link yo'q, har sahifada bitta H1, o'z canonical va hreflang, JSON-LD to'g'ri.
- Lighthouse (mobil): Performance 91–99, Accessibility 100, Best practices 100, SEO 100.
