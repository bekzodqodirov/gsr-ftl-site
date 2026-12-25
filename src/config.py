"""Single source of truth for the GSR FTL site (ftl.gsrlogistics.uz).

Every fact here comes from gsrlogistics.uz (checked 2026-12-15) or from the owner.
Change a value and run build.py again: pages, structured data, llms.txt and sitemap all follow.
"""

DOMAIN = "https://ftl.gsrlogistics.uz"     # no trailing slash
PARENT = "https://gsrlogistics.uz"
AVIA = "https://avia.gsrlogistics.uz"
PARENT_ORG_ID = "https://gsrlogistics.uz/#organization"
BUILD_DATE = "2026-12-15"
PRICES_DATE = "2026-09-08"                  # date of the container prices published on gsrlogistics.uz

# Rail container prices are not published (owner, 2026-12-22, gsrlogistics.uz PR #32: quoted on request because they keep
# changing). None = 'on request' on every page, in JSON-LD and in the load helper; put numbers back to print a range.
# Max weight 27 t per container (owner, 2026-12-15).
CONTAINERS = [
    # code, price from, price to (USD), max tonnes, volume m3 text
    ("20GP", None, None, 27, "33"),
    ("40HQ", None, None, 27, "67–76"),
]
RAIL_DAYS = "20–35"
CONT_FREE_DAYS, CONT_DAY_USD = 14, 25        # container free days at destination, then USD per day (owner)
TRUCK_FREE_DAYS, TRUCK_DAY_USD = 3, 100      # truck waiting: free days, then USD per day (owner)
TRUCK_MAX_M3, TRUCK_MAX_T = 150, 29          # largest truck the owner offers (by axles and type)
# Capacities used by the load helper on the home page: (m3 actually loadable, tonnes)
CALC_CAPS = {"truck": [TRUCK_MAX_M3, TRUCK_MAX_T], "c20": [28, 27], "c40": [68, 27]}
INSURANCE_FROM = "0.5"                       # % of cargo value (owner)
PAY_AFTER_ARRIVAL = True                     # 100% payment after arrival (owner)

# Full-truck (FTL) prices: filled in when the owner answers. Empty -> pages say "price in the quote".
# Each row: (from_city_key, usd_from, days) e.g. ("yiwu", 7000, "12–16")
FTL_PRICES = []

AVIA_MIN_KG = 200           # owner, 2026-12-15

# Sales contact for GSR FTL (owner, 2026-12-15; t.me/bekzodGSR checked live). Same number on WhatsApp.
TG_SALES = "bekzodGSR"
TEL_SALES = "+998902405077"
TEL_SALES_H = "+998 90 240 50 77"

# Company / office (gsrlogistics.uz /aloqa/)
TEL_OFFICE = "+998950183333"
TEL_OFFICE_H = "+998 95 018 33 33"
TEL_WA = "+998902405077"
TEL_WA_H = "+998 90 240 50 77"
EMAIL = "b.e.kodirov@gmail.com"
TG_MAIN = "bekzodkodirov556"
TG_BOT = "GSR_GROUP_AGENT_bot"
TG_CHANNEL = "gsrlogistics"
INSTAGRAM = "gsrgroup.uz"
FACEBOOK = "gsrlogistics"
YANDEX_MAP = "https://yandex.uz/maps/org/98882247475/"
GEO = (41.3208, 69.2531)
POSTCODE = "100011"

# China receiving warehouse (published on gsrlogistics.uz /aloqa/)
YIWU_ADDR = "浙江省义乌市稠江街道荷花南街2255号"
YIWU_RECV = "周先生（小周）"
YIWU_TEL = "+86 134 2908 9596"
GZ_ADDR = "广州市白云区钟落潭镇小罗永宁路89号 嘉宇物流有限公司"
GZ_TEL = "+86 185 8851 5113, +86 186 2077 6057"

# Parent site pages (checked live 2026-12-15)
P = {
    "avto":     {"uz": "/xizmatlar/avto-kargo/", "ru": "/ru/uslugi/avto-kargo/", "en": "/en/services/truck-cargo/"},
    "rail":     {"uz": "/xizmatlar/temir-yol-konteyner/", "ru": "/ru/uslugi/zhd-konteyner/", "en": "/en/services/rail-container/"},
    "sourcing": {"uz": "/xizmatlar/tovar-topish/", "ru": "/ru/uslugi/poisk-tovarov/", "en": "/en/services/sourcing/"},
    "customs":  {"uz": "/xizmatlar/bojxona/", "ru": "/ru/uslugi/tamozhnya/", "en": "/en/services/customs/"},
    "home":     {"uz": "/", "ru": "/ru/", "en": "/en/"},
}

LANGS = ["uz", "ru", "en", "zh"]

# page key -> slug per language (None = page not in that language)
PAGES = {
    "home":      {"uz": "",                        "ru": "ru/",                          "en": "en/", "zh": "zh/"},
    "truck":     {"uz": "fura-xitoydan/",          "ru": "ru/fura-iz-kitaya/",           "en": None, "zh": None},
    "container": {"uz": "konteyner-xitoydan/",     "ru": "ru/kontejner-iz-kitaya/",      "en": None, "zh": None},
    "customs":   {"uz": "bojxona/",                "ru": "ru/rastamozhka/",              "en": None, "zh": None},
    "process":   {"uz": "qanday-ishlaymiz/",       "ru": "ru/kak-my-rabotaem/",          "en": None, "zh": None},
    "yiwu":      {"uz": "ivu-toshkent-fura/",      "ru": "ru/fura-iu-tashkent/",         "en": None, "zh": None},
    "guangzhou": {"uz": "guanchjou-toshkent-fura/", "ru": "ru/fura-guanchzhou-tashkent/", "en": None, "zh": None},
    "faq":       {"uz": "savollar/",               "ru": "ru/voprosy/",                  "en": None, "zh": None},
    "contacts":  {"uz": "aloqa/",                  "ru": "ru/kontakty/",                 "en": None, "zh": None},
}
