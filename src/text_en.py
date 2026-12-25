"""English texts (home page only). Facts: gsrlogistics.uz (checked 2026-12-15) and the owner."""

STEPS = [
    ("Request", "Send the cargo name, volume (m³), weight, factory city and the date the goods will be ready."),
    ("Written quote", "Price, transit time, route and what the price includes. The quote is valid for 1 week."),
    ("Contract and documents", "We sign a contract and help with the e-contract (EEISVO), invoice and packing list."),
    ("Loading in China", "The truck or container comes to the factory, or the cargo is consolidated at the Yiwu warehouse. Inspection and photo report on request."),
    ("Tracking", "Your manager reports every stage: loading, border, transit, Uzbek customs post."),
    ("Customs, delivery, payment", "We clear customs in Uzbekistan and deliver to your warehouse. You pay 100% after the cargo arrives."),
]

T = {
    "skip": "Skip to main content",
    "menu": "Menu",
    "crumb_home": "Home",
    "nav": {"home": "Home", "truck": "Truck", "container": "Container", "customs": "Customs", "process": "How we work",
            "yiwu": "Yiwu → Tashkent", "guangzhou": "Guangzhou → Tashkent", "faq": "FAQ", "contacts": "Contact"},
    "ui": {"lang": "Site language", "nav": "Main menu", "quick": "Quick contact", "bc": "Breadcrumbs",
           "home": "GSR FTL, home", "stats": "Key figures"},
    "tagline": "Truck · Container · Air — full loads only",
    "btn_quote": "Get a quote",
    "btn_tg": "Message on Telegram",
    "btn_call": "Call",
    "mbar_q": "Get a quote",
    "mbar_call": "Call",
    "hello": "Hello! I'm writing from the GSR FTL website: I need a price for a large shipment.",
    "hmeta": "We usually reply within 15 minutes · Mon–Sat, 9:00–19:00 (Tashkent) · since 2018",
    "city": {"tas": "Tashkent", "ala": "Almaty", "khg": "Khorgos", "urc": "Urumqi", "yiw": "Yiwu"},
    "manifest": {
        "h": "Cargo manifest", "r": "CN → UZ",
        "rows": [
            ("FTL", "Full truck, any type", "up to 150 m³ and 29 t", "get a price", True),
            ("40HQ", "Container, 40 ft", "67–76 m³ · up to 27 t", "get a price", False),
            ("20GP", "Container, 20 ft", "~33 m³ · up to 27 t", "get a price", False),
            ("AIR", "Large air shipment", "from %AVIA_MIN% kg · Beijing, Urumqi, Guangzhou", "5–10 days", False),
        ],
        "foot_l": "Payment after arrival", "foot_r": "100%",
    },
    "stats": [("100", "+", "trucks and containers a month"), ("100", "%", "payment after the cargo arrives"),
              ("2018", "", "working with China since"), ("400", "+", "clients of GSR Logistics")],
    "steps": STEPS,
    "howto": "How to ship a full truck or container from China to Uzbekistan",
    "calc": {"vol": "Volume", "t": "t", "wt": "Weight",
             "hint": "The truck type is matched to the cargo. Real loadable container volume: 40HQ ~68 m³, 20GP ~28 m³. Your manager makes the exact plan from the packing list.",
             "cap_h": "Capacity",
             "caps": ["Truck: up to 150 m³ and 29 t (by type and axles)", "40HQ: 67–76 m³, up to 27 t", "20GP: ~33 m³, up to 27 t", "Air: from %AVIA_MIN% kg"],
             "res_k": "Options for your cargo", "go": "Get a quote for this volume"},
    "js": {"truck": "truck", "truckSub": "up to 150 m³ / 29 t, your cargo only", "fromFmt": "from {}", "perAll": "in total",
           "inQuote": "Price in quote", "quoteSub": "depends on the route", "contSub": "Rail, 20–35 days", "approx": "approx.",
           "air": "Large air shipment", "airSub": "5–10 days, from %AVIA_MIN% kg", "airLink": "air prices",
           "lcl": "LCL / groupage", "lclSub": "Cheaper per m³ for small volumes",
           "tipSmall": "Below 10 m³ a full truck or container is expensive: groupage (LCL) is cheaper.",
           "tip": "A truck is usually faster, a container cheaper. We compare both in one quote.",
           "msgHead": "GSR FTL — quote request", "mMode": "Transport", "mFrom": "From", "mCargo": "Cargo", "mSize": "Volume",
           "mDate": "Ready date", "mName": "Name", "mPhone": "Phone", "tShort": "t"},
    "numloc": "en-US",
    "quote": {"h": "Quote request", "mode_l": "Transport",
              "modes": [("truck", "Full truck"), ("container", "Container"), ("air", "Air %AVIA_MIN% kg+"), ("any", "Not sure")],
              "from_l": "From", "origins": ["Yiwu", "Guangzhou", "Foshan", "Shenzhen", "Shanghai / Ningbo", "Urumqi / Kashgar", "Other city"],
              "cargo_l": "Cargo", "cargo_ph": "E.g. women's clothing, tiles, furniture",
              "vol_l": "Volume, m³", "wt_l": "Weight, t", "date_l": "Ready date", "date_ph": "E.g. 20 January",
              "name_l": "Name or company", "phone_l": "Phone", "err": "Please enter your phone number.",
              "submit": "Send via Telegram",
              "note": "The button opens Telegram with a ready message; the site stores nothing. No Telegram? Call %TEL_H%.",
              "sent": "Message ready. If Telegram did not open, copy the text and send it:", "open": "Open Telegram", "copy": "Copy"},
    "contact": {"eb": "Get a quote", "h": "Get a written quote for your cargo",
                "intro": "Send the cargo, volume and city. Your manager replies with a written quote that gives you:",
                "get": ["One price for the whole service, or each service priced separately",
                        "Truck and container options with transit times",
                        "The border and route chosen for your cargo, price and queues",
                        "1 week validity, and payment 100% after the cargo arrives"],
                "mgr_l": "Sales manager", "reply": "Usually replies within 15 minutes in working hours", "office_l": "Office",
                "addr": "Tashkent, Shaykhontohur district, 27 Alisher Navoi street (next to Alisher Navoi metro)",
                "map": "Map", "hours": "Monday–Saturday, 9:00–19:00 (Tashkent time)"},
    "addr": {"yiwu_h": "Yiwu warehouse (main)", "yiwu_note": "Receiver and phone", "gz_h": "Guangzhou receiving point",
             "gz_note": "Phones", "copy": "Copy"},
    "redir": {"p": "<b>Smaller shipment?</b> Under 10 m³ or a few hundred kilograms, the GSR Logistics groupage (LCL) service is cheaper.",
              "btn": "gsrlogistics.uz"},
    "footer": {"about": "GSR FTL is the bulk cargo division of GSR Logistics (Imex services LLC): full trucks, full containers and air shipments from %AVIA_MIN% kg from China to Uzbekistan. Since 2018.",
               "c1": "Sections", "c2": "GSR group", "c3": "Contact",
               "group": [("url:https://gsrlogistics.uz/en/", "GSR Logistics — groupage"), ("avia", "GSR Air Cargo — air"),
                         ("parent:rail", "Rail containers"), ("parent:sourcing", "Sourcing in China"),
                         ("url:https://t.me/gsrlogistics", "Telegram channel")],
               "sales": "Sales", "office": "Office", "addr": "Tashkent, Shaykhontohur, 27 Alisher Navoi street",
               "copy": "© 2026 GSR Logistics (Imex services LLC)", "upd": "Updated: 15.12.2026"},
    "notfound": {"title": "Page not found", "h": "This page does not exist", "p": "The address may have changed. Start from the home page or message our manager.",
                 "btn": "Home"},
    "ld": {"alt_names": ["GSR FTL", "GSR Logistics FTL", "GSR Freight"],
           "org_desc": "GSR FTL is the bulk cargo division of GSR Logistics: full truckloads (FTL), full rail containers (20GP, 40GP, 40HQ, 45HQ) and air shipments from %AVIA_MIN% kg from China to Uzbekistan, with customs clearance and documents. Payment after arrival. Tashkent, since 2018.",
           "site_alt": "GSR FTL — trucks and containers from China",
           "truck_name": "Full truckload (FTL) from China to Uzbekistan",
           "truck_desc": "A truck carrying one client's cargo only (up to 150 m³ and 29 t, any type matched to the cargo): from anywhere in China to anywhere in Uzbekistan, with customs clearance. 100% payment after arrival.",
           "cont_name": "Rail container from China to Tashkent (20GP, 40HQ)",
           "cont_desc": "Full container (20GP, 40GP, 40HQ, 45HQ) by rail via Kazakhstan, from any Chinese station to any Uzbek station: 20–35 days, up to 27 t, price on request.",
           "cust_name": "Customs clearance (imports from China)",
           "cust_desc": "HS code selection, duty and 12% VAT calculated in advance, contract, invoice, certificates and customs declaration (GTD).",
           "audience": "Wholesale importers, distributors and manufacturers"},
    "llms": """# GSR FTL — full trucks and full containers from China to Uzbekistan

> GSR FTL (ftl.gsrlogistics.uz) is the bulk cargo division of GSR Logistics (Imex services LLC, Tashkent, Uzbekistan; working with China since 2018). It handles only large shipments: full truckloads (FTL), full rail containers (FCL) and air shipments from %AVIA_MIN% kg, from anywhere in China to anywhere in Uzbekistan, with customs clearance. Parcels and groupage (LCL) are handled by gsrlogistics.uz.

Key facts (December 2026):
- Full truck (FTL): any truck type matched to the cargo, up to 150 m³ and 29 t (depends on type and axles). Pickup anywhere in China, delivery anywhere in Uzbekistan (regions priced extra). The border crossing is chosen by cargo type, price and congestion. Cargo is normally transshipped at the border; a direct truck without transshipment is available on request. Half a truck is possible but priced as a full truck. Waiting: 3 days free, then USD 100 per day. Price on request.
- Rail container (FCL): 20GP, 40GP, 40HQ, 45HQ and SOC. Any Chinese station to any Uzbek station, via Alashankou–Dostyk or Khorgos–Altynkol, regular trains, 20–35 days, up to 27 t per container, cargo is not transshipped. Price to the destination station on request, because rail tariffs change often. Container free for 14 days, then USD 25 per day.
- Air: from %AVIA_MIN% kg, from Beijing, Urumqi and Guangzhou, 5–10 days, charter when the cargo suits. Details: https://avia.gsrlogistics.uz/
- Payment: 100% after the cargo arrives; cash (UZS), bank card, or invoice for companies. Insurance from 0.5% of the cargo value. Written quotes are valid for 1 week.
- Scale: 100+ trucks and containers a month; 400+ clients of GSR Logistics.
- Customs in Uzbekistan: HS code selection, duty 0–30% (doubled without a certificate of origin), 12% VAT, documents, customs declaration.
- In China: main warehouse in Yiwu (consolidation of several suppliers, inspection, labelling), receiving point in Guangzhou, Kashgar.
- Sales contact: Telegram https://t.me/%TG%, phone and WhatsApp %TEL_H%; requests are usually answered within 15 minutes in working hours. Office %TELO_H%, 27 Alisher Navoi street, Shaykhontohur district, Tashkent 100011, Mon–Sat 9:00–19:00.""",
}

ROUTE_KZ = {"h": "Truck via Kazakhstan", "meta": "Khorgos border, example",
            "stops": [("Yiwu", "factory or warehouse"), ("Urumqi", ""), ("Khorgos", "China — Kazakhstan"), ("Almaty", ""),
                      ("Shymkent", ""), ("Yallama", "Uzbek border post"), ("Tashkent", "your warehouse")]}
ROUTE_KG = {"h": "Truck via Kyrgyzstan", "meta": "Irkeshtam or Torugart, example",
            "stops": [("Kashgar", "GSR receiving point"), ("Irkeshtam / Torugart", "China — Kyrgyzstan"), ("Osh", ""),
                      ("Andijan", "Uzbekistan"), ("Tashkent", "your warehouse")]}
ROUTE_RAIL = {"h": "Container by rail", "meta": "20–35 days",
              "stops": [("Any station in China", "Yiwu, Shanghai, Guangzhou, etc."), ("Urumqi", ""), ("Alashankou or Khorgos", "gauge change"),
                        ("Kazakhstan", "transit"), ("Saryagash", ""), ("Any station in Uzbekistan", "Tashkent and regions")],
              "note": "We ship through both borders: Alashankou — Dostyk and Khorgos — Altynkol. Trains run regularly. Cargo inside the container is not transshipped."}

Q_SMALL = ("Do you take small shipments?",
           "No. GSR FTL only handles full trucks, full containers and air shipments from %AVIA_MIN% kg. Below 10 m³, the GSR Logistics groupage service is cheaper: <a href=\"https://gsrlogistics.uz/en/\">gsrlogistics.uz</a>.")
Q_PAY = ("How do I pay?",
         "100% after the cargo arrives. Cash (in UZS), bank card, or invoice for companies.")
Q_TRUCK_PRICE = ("How much does a full truck cost?",
                 "It depends on the loading city, border, truck type, cargo and season. We price each service (transport, customs, delivery, insurance) separately or as one package. The written quote is valid for 1 week. Send a request or message @%TG% on Telegram.")
Q_CONT_PRICE = ("How much does a container cost?",
                "We quote it on request, because rail tariffs change often. It depends on the container type, departure station, cargo weight and season, and is given to the station in Uzbekistan. A written quote is valid for 1 week.")
Q_WHICH = ("Truck or container: which is better?",
           "A container is usually cheaper but takes 20–35 days by rail. A truck is faster and goes door to door. We compare both in one quote.")
Q_TRUCK_TYPES = ("What trucks do you have?",
                 "Any type for the cargo: curtain-sider, reefer, flatbed, lowbed, high-volume and smaller trucks. The largest takes up to 150 m³ and 29 t; capacity depends on the truck type and number of axles.")
Q_TRANSSHIP = ("Is the cargo transshipped at the border?",
               "By default yes: the cargo is moved to another truck at the border. On request we provide a direct truck from China to the destination without transshipment. Container cargo is never transshipped.")
Q_HALF = ("Can I book half a truck?",
          "Yes, but it is still FTL: the truck carries only your cargo and is priced as a full truck. For small volumes groupage is cheaper.")
Q_WAIT = ("How long does the truck wait at loading or unloading?",
          "3 days free, then $100 per day.")
Q_REGION = ("Do you deliver outside Tashkent?",
            "Yes, anywhere in Uzbekistan. Delivery to a region is priced extra depending on the cargo and the region.")
Q_TYPES = ("Which container types are available?",
           "20GP, 40GP, 40HQ and 45HQ, plus SOC (shipper-owned, the container stays with you). Up to 27 t per container.")
Q_STATIONS = ("Which stations do you ship from?",
              "Any station in China to any station in Uzbekistan. The price is quoted to the station; trains run regularly.")
Q_RETURN = ("How many free days for the container?",
            "14 days free, then $25 per day. Unload the cargo and return the container within that time.")
Q_BORDER = ("Which border does the container cross?",
            "We use both: Alashankou — Dostyk and Khorgos — Altynkol. At the border the container is moved to a broad-gauge wagon (1,435 mm to 1,520 mm); the cargo inside is not transshipped.")
Q_CUSTOMS = ("Who handles customs clearance?",
             "We do. If you import in your company's name, we choose the 10-digit HS code and calculate the duty and 12% VAT before the cargo leaves China. Duty is 0–30% by code and doubles without a certificate of origin.")
Q_DOCS = ("Which documents are needed?",
          "A foreign trade contract registered in the EEISVO (E-Contract) system, invoice, packing list, CMR (truck) or SMGS (rail), certificate of origin and, if required, a certificate of conformity or sanitary (SES) conclusion. We help prepare them.")
Q_INS = ("Is the cargo insured?",
         "Optional: from 0.5% of the cargo value.")
Q_REPLY = ("How fast do you reply to a request?",
           "Usually within 15 minutes in working hours (Monday–Saturday, 9:00–19:00 Tashkent time). To get a price faster, send the cargo, volume, weight and city in one message.")
Q_QUOTE_TIME = ("How long is a written quote valid?",
                "Send the cargo list, volume and weight, and we prepare the final written quote. It is valid for 1 week.")
Q_AIR = ("Can I send a large shipment by air?",
         "Yes, from %AVIA_MIN% kg: from Beijing, Urumqi and Guangzhou, 5–10 days. Charter flights when the cargo suits. Details: <a href=\"https://avia.gsrlogistics.uz/en/\">avia.gsrlogistics.uz</a>.")
Q_FIXED = ("Can I get a fixed price for monthly shipments?",
           "Yes: for importers shipping one or more containers or trucks a month, price and schedule are agreed in advance. GSR ships over 100 trucks and containers a month.")

FAQ = [
    ("General", [Q_SMALL, Q_PAY, Q_REPLY, Q_QUOTE_TIME, Q_WHICH, Q_INS, Q_FIXED, Q_AIR]),
    ("Full truck", [Q_TRUCK_PRICE, Q_TRUCK_TYPES, Q_TRANSSHIP, Q_HALF, Q_WAIT, Q_REGION]),
    ("Container", [Q_CONT_PRICE, Q_TYPES, Q_STATIONS, Q_BORDER, Q_RETURN]),
    ("Customs", [Q_CUSTOMS, Q_DOCS]),
]

PAGES = {
    "home": {
        "title": "Full Truck & Container Shipping China to Uzbekistan | GSR FTL",
        "desc": "China to Uzbekistan, large shipments only: full trucks (up to 150 m³, 29 t), rail containers (20GP–45HQ), air from %AVIA_MIN% kg. Pay after arrival.",
        "og": "Full trucks and containers from China", "og_sub": "Large shipments only: FTL · 20GP · 40HQ · air %AVIA_MIN% kg+",
        "eb": "GSR Logistics · bulk cargo division",
        "h1": "Full trucks and containers from China.", "h1g": "Large shipments only.",
        "lead": "A dedicated service for wholesale importers: full trucks, full rail containers and air shipments from %AVIA_MIN% kg. From anywhere in China to anywhere in Uzbekistan, with customs clearance. You pay 100% after the cargo arrives.",
        "sections": [
            ("svc", {"id": "services", "eb": "Services", "h": "Three modes, one condition: the shipment must be large",
                     "intro": "We do not handle parcels or groupage. This division only works with full trucks, full containers and air shipments from %AVIA_MIN% kg.",
                     "items": [
                         {"tag": "FTL · TRUCK", "h": "Full truck", "dk": True,
                          "p": "The truck carries only your cargo: from a factory in any Chinese city or from the Yiwu warehouse. The truck type is matched to the cargo.",
                          "dl": [("Capacity", "up to 150 m³, 29 t"), ("Type", "any, matched to cargo"), ("From", "anywhere in China"), ("Price", "in the quote, valid 1 week")],
                          "link": ("#calculator", "Check your volume")},
                         {"tag": "FCL · CONTAINER", "h": "Full container",
                          "p": "By rail in 20GP, 40GP, 40HQ or 45HQ: the cheapest way for heavy and bulky lots. The cargo is not transshipped on the way.",
                          "dl": [("Types", "20GP, 40GP, 40HQ, 45HQ"), ("Price", "on request"), ("Transit", "20–35 days"), ("Weight", "up to 27 t")],
                          "link": ("#routes", "Rail route")},
                         {"tag": "AIR · %AVIA_MIN% KG+", "h": "Large air shipment",
                          "p": "For urgent lots: from %AVIA_MIN% kg, from Beijing, Urumqi and Guangzhou. Charter when the cargo suits.",
                          "dl": [("Minimum", "%AVIA_MIN% kg"), ("Transit", "5–10 days"), ("Airports", "Beijing, Urumqi, Guangzhou"), ("Charter", "for suitable cargo")],
                          "link": ("avia", "Air prices")},
                     ]}),
            ("calc", {"id": "calculator", "eb": "Load calculator", "h": "Which transport fits your cargo?",
                      "intro": "Enter volume and weight to see how many trucks or containers you need. We give the price in a written quote."}),
            ("cards", {"id": "why", "eb": "Why GSR FTL", "h": "Everything a large shipper needs in one place", "cols": 4,
                       "items": [
                           ("cash", "Pay after arrival", "You pay 100% after the cargo arrives in Uzbekistan."),
                           ("route", "Anywhere to anywhere", "We pick up in any Chinese city and deliver anywhere in Uzbekistan."),
                           ("chart", "100+ trucks and containers a month", "We move large volumes every day: trucks, borders and customs."),
                           ("brief", "One account manager", "One person answers from your first request to unloading: price, documents, status."),
                           ("shield", "In-house customs", "We choose the 10-digit HS code and calculate duty and VAT before the cargo ships."),
                           ("factory", "Our team in China", "4 Chinese-speaking staff work with factories and check loading and quality."),
                           ("whs", "Yiwu warehouse", "We consolidate several factories' goods into one truck or container."),
                           ("doc", "Contract and documents", "Contract, invoice, packing list, CMR or SMGS, transit documents. Invoices for companies."),
                       ]}),
            ("routes", {"id": "routes", "eb": "Routes", "h": "Three ways from China to Uzbekistan",
                        "intro": "We choose the border by cargo type, price, congestion and other factors. The truck routes below are examples.",
                        "items": [ROUTE_KZ, ROUTE_KG, ROUTE_RAIL]}),
            ("steps", {"id": "process", "eb": "Process", "h": "From request to your warehouse in 6 steps", "items": "STEPS"}),
            ("two", {"id": "customs", "eb": "Customs", "h": "Customs clearance in Uzbekistan",
                     "intro": "On a large lot, duty and taxes often cost more than the freight. We calculate them before the cargo leaves China.",
                     "a": ("What we do", ["Choose the 10-digit HS code for each item", "Calculate duty (0–30%) and 12% VAT in advance",
                                          "Prepare the contract, invoice and packing list with the factory",
                                          "Certificates of origin and conformity when required", "File the declaration (GTD) and release the cargo",
                                          "Uzbek-language labels at the Yiwu warehouse"]),
                     "b": ("Documents", ["Foreign trade contract registered in EEISVO (E-Contract)", "Invoice and packing list",
                                         "CMR (truck) or SMGS (rail)", "Certificate of origin (without it duty doubles)",
                                         "Certificate of conformity or SES conclusion if required"]),
                     "note": "GSR can also act as the importer: duties are then included in the quote and you receive an electronic invoice."}),
            ("addr", {"id": "warehouses", "eb": "China addresses", "h": "Receiving addresses in China",
                      "intro": "Give this address to your supplier. Get your GS code from the manager before the goods are sent."}),
            ("redir", {}),
            ("faq", {"id": "faq", "eb": "FAQ", "h": "Frequently asked questions", "items": "ALL"}),
            ("contact", {"preset": "truck"}),
        ],
    },
}
