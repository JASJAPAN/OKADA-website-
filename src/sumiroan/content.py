# -*- coding: utf-8 -*-
"""炭炉庵 天文館店 サイトの文言と店舗データ。言語順は (ja, en)。
事実の出どころ：ホットペッパー・ぐるなび掲載（2026-11-26 時点）と、店内の冬単品メニュー（2026-11-22 印刷用）。
媒体同士で食い違う項目（席数・喫煙・最寄りからの時間）は、確認がとれるまで控えめに書くか載せない。"""

LANGS = ["ja", "en"]
LANG_LABEL = {"ja": "日本語", "en": "English"}
HTML_LANG = {"ja": "ja", "en": "en"}

SITE_URL = "https://sumiroan.onrender.com"  # 独自ドメインを取ったら差し替える
API_URL = ""  # 予約リクエストの受け口（全店共通）。空の間はフォームを出さず、電話の案内だけを出す
STORE_ID = "sumiroan"
TEL = "099-248-9242"
TEL_INTL = "+81-99-248-9242"
MAP_Q = "https://www.google.com/maps/search/?api=1&query=%E7%82%AD%E7%82%89%E5%BA%B5+%E5%A4%A9%E6%96%87%E9%A4%A8%E5%BA%97+%E9%B9%BF%E5%85%90%E5%B3%B6%E5%B8%82%E6%9D%B1%E5%8D%83%E7%9F%B3%E7%94%BA1-26"
SAME_AS = ["https://www.hotpepper.jp/strJ003474520/", "https://r.gnavi.co.jp/1428n7px0000/"]

STORE = {
    "name": ("炭炉庵 天文館店", "Sumiroan Tenmonkan"),
    "kana": "すみろあん",
    "full": "完全個室居酒屋 黒豚しゃぶしゃぶと生本まぐろ 炭炉庵 天文館店",
    "tag": ("黒豚しゃぶしゃぶと生本まぐろ ｜ 完全個室居酒屋", "Kurobuta shabu-shabu & fresh bluefin tuna ｜ Private-room izakaya"),
    "addr": ("〒892-0842 鹿児島県鹿児島市東千石町1-26 フォリス観光ビル天文館 地下1階",
             "Foris Kanko Bldg. Tenmonkan B1F, 1-26 Higashisengoku-cho, Kagoshima City, Kagoshima 892-0842, Japan"),
    "addr_ja": "鹿児島県鹿児島市東千石町1-26 フォリス観光ビル天文館 地下1階",
}

T = {
 "skip": ("本文へ", "Skip to content"),
 "nav_top": ("トップ", "Home"),
 "nav_course": ("コース・料理", "Courses & Menu"),
 "nav_room": ("個室・宴会", "Private Rooms & Parties"),
 "nav_access": ("アクセス", "Access"),
 "nav_reserve": ("ご予約", "Reservations"),
 "cta_call": ("電話で予約する", "Call to reserve"),
 "cta_course": ("コースを見る", "View courses"),
 "cta_room": ("個室・宴会を見る", "Rooms & parties"),
 "cta_menu": ("料理をすべて見る", "See the full menu"),
 "tax": ("税込", "tax incl."),
 "open_now": ("ただいま営業中", "Open now"),
 "closed_now": ("ただいま準備中", "Closed now"),

 # メタ
 "t_top": ("炭炉庵 天文館店｜黒豚しゃぶしゃぶと生本まぐろの完全個室居酒屋【公式】",
           "Sumiroan Tenmonkan | Kurobuta shabu-shabu & bluefin tuna, private-room izakaya in Kagoshima"),
 "d_top": ("鹿児島・天文館の完全個室居酒屋「炭炉庵（すみろあん）」公式サイト。鹿児島黒豚のしゃぶしゃぶは出汁6種から2つ選べる二色鍋。生本まぐろ、冬の土鍋ご飯、飲み放題付き宴会コース3,500円から。天文館通電停すぐ、16時〜24時、無休。",
           "Official site of Sumiroan, a private-room izakaya in Tenmonkan, Kagoshima. Kagoshima kurobuta pork shabu-shabu with two broths chosen from six, fresh bluefin tuna, winter clay-pot rice, and party courses with free-flow drinks from ¥3,500. Open 16:00–24:00 daily."),
 "t_course": ("コース・料理｜炭炉庵 天文館店【公式】", "Courses & Menu | Sumiroan Tenmonkan"),
 "d_course": ("炭炉庵 天文館店のコースと料理。飲み放題付き宴会コースは3,500円〜8,000円の6価格、それぞれ鍋なし・鍋ありを選べます。黒豚しゃぶしゃぶ1人前2,178円、生本まぐろ、冬限定の土鍋ご飯7種の価格も掲載。",
              "Courses and dishes at Sumiroan Tenmonkan. Six party-course prices from ¥3,500 to ¥8,000 with free-flow drinks, each with or without hot pot. Kurobuta shabu-shabu ¥2,178 per person, bluefin tuna dishes and seven winter clay-pot rice dishes."),
 "t_room": ("個室・宴会｜天文館で2名から大人数まで｜炭炉庵 天文館店【公式】", "Private Rooms & Parties | Sumiroan Tenmonkan"),
 "d_room": ("炭炉庵 天文館店は全席が掘りごたつの完全個室。2名・4名・6名・8名の個室があり、部屋をつなげて大人数の宴会にも対応します。忘年会・歓送迎会・接待・二次会のご相談はお電話で。天文館通電停すぐ。",
            "Every seat at Sumiroan Tenmonkan is in a private room with sunken-floor seating. Rooms for 2, 4, 6 and 8 guests, joined together for large parties. Call us for year-end parties, business dinners and after-parties."),

 # ヒーロー
 "hero_k": ("鹿児島・天文館 ｜ 完全個室居酒屋", "Tenmonkan, Kagoshima ｜ Private-room izakaya"),
 "hero_h": ("黒豚しゃぶしゃぶと、生本まぐろ。", "Kurobuta shabu-shabu and fresh bluefin tuna."),
 "hero_p": ("鹿児島黒豚を、六つの出汁から二つ選んで味わう二色鍋。生の本まぐろ、炭火で焼くかつおと地鶏。全席、掘りごたつの個室でお出しします。天文館通電停からすぐ、夕方4時から深夜0時まで。",
            "Kagoshima kurobuta pork in a split pot with two broths you choose from six. Fresh, never-frozen bluefin tuna. Bonito and local chicken seared over charcoal. All served in private rooms with sunken-floor seating, steps from Tenmonkan-dori tram stop, 4 pm to midnight."),
 "f1_k": ("営業時間", "Hours"), "f1_v": ("16:00〜24:00（L.O. 23:30）・無休", "16:00–24:00 (L.O. 23:30), open daily"),
 "f2_k": ("お席", "Seating"), "f2_v": ("全席 掘りごたつの完全個室", "All private rooms, sunken-floor seating"),
 "f3_k": ("コース", "Party courses"), "f3_v": ("3,500円〜（飲み放題付・税込）", "from ¥3,500 with free-flow drinks"),
 "f4_k": ("場所", "Location"), "f4_v": ("天文館通電停すぐ・地下1階", "By Tenmonkan-dori tram stop, B1F"),

 # 三つの名物
 "sig_k": ("名物", "What we are known for"),
 "sig_h": ("炭炉庵の三つの名物。", "Three things to order at Sumiroan."),
 "s1_n": ("鹿児島黒豚の贅沢しゃぶしゃぶ", "Kagoshima kurobuta shabu-shabu"),
 "s1_d": ("一つの鍋を二つに仕切った二色鍋で、六種の出汁から二つを選べます。1人前 2,178円（税込）、2人前から承ります。",
          "Served in a split pot, with two broths chosen from six. ¥2,178 per person (tax incl.), minimum two servings."),
 "s2_n": ("生本まぐろ", "Fresh bluefin tuna"),
 "s2_d": ("冷凍していない生の本まぐろ。希少部位のトロ刺し（1,848円）、生本まぐろと生まぐろのレアステーキ2種食べ比べ（2,728円）、ユッケ、山掛けなど。",
          "Never-frozen bluefin. Fatty toro sashimi (¥1,848), seared rare steak of two kinds of tuna (¥2,728), tuna yukhoe, tuna with grated yam and more."),
 "s3_n": ("冬だけの土鍋ご飯", "Winter clay-pot rice"),
 "s3_d": ("ご注文をいただいてから土鍋で炊き上げます。本まぐろ・いくら・うにの「贅沢三宝」をはじめ七種。1,428円〜2,748円（税込）、2人前から。炊き上がりまで約20分。",
          "Cooked to order in a clay pot. Seven kinds, led by the bluefin, salmon roe and sea urchin pot. ¥1,428–¥2,748 (tax incl.), minimum two servings, about 20 minutes."),
 "dashi_h": ("選べる出汁 六種", "Six broths to choose from"),
 "dashi_note": ("コースでは、ご予約の際に出汁を二つお選びください。ご指定がない場合は、かつお香る和風だしと甘辛すき焼きだしでご用意します。",
                "For courses, please choose two broths when you book. If none are specified, we prepare the bonito broth and the sukiyaki broth."),

 # コース
 "course_k": ("宴会コース", "Party courses"),
 "course_h": ("飲み放題付きコースは、3,500円から8,000円まで。", "Courses with free-flow drinks, ¥3,500 to ¥8,000."),
 "course_p": ("どの価格にも「鍋なし」と「鍋あり」があり、品数と価格は同じです。全コース飲み放題付き、個室をご用意します。2名様から、当日のご予約も承ります。",
              "Each price comes with or without hot pot, at the same price and number of dishes. Every course includes free-flow drinks and a private room. From two guests; same-day bookings are welcome."),
 "th_price": ("価格（税込・お一人様）", "Price per person (tax incl.)"),
 "th_name": ("コース", "Course"), "th_count": ("品数", "Dishes"),
 "th_nabe0": ("鍋なしの主な料理", "Without hot pot"), "th_nabe1": ("鍋ありの主な料理", "With hot pot"),
 "course_note": ("料理は仕入れと季節により変わることがあります。12月26日〜1月3日は年末年始料金として、お一人様500円を加算します。",
                 "Dishes may change with supply and season. From 26 December to 3 January a year-end surcharge of ¥500 per person applies."),
 "plan_h": ("飲み放題だけ・二次会", "Drinks only and after-parties"),
 "p1_n": ("単品飲み放題（プレミアム）", "Free-flow drinks only (premium)"),
 "p1_d": ("120分。生ビール、ハイボール、サワー、カクテル、日本酒、焼酎など30種以上。料理はお好きな単品で。",
          "120 minutes. Draft beer, highballs, sours, cocktails, sake, shochu and more: over 30 kinds. Order food à la carte."),
 "p2_n": ("二次会プラン（21時以降）", "After-party plan (from 21:00)"),
 "p2_d": ("個室で150分の飲み放題と、おつまみ3品。", "150 minutes of free-flow drinks in a private room with three snacks."),

 # 単品
 "alc_k": ("単品料理", "À la carte"),
 "alc_h": ("単品でも、お好きなものを。", "Order what you like, dish by dish."),
 "alc_note": ("価格はすべて税込です。掲載は一部で、内容と価格は変わることがあります。", "All prices include tax. This is part of the menu; dishes and prices may change."),
 "c_shabu": ("黒豚しゃぶしゃぶ・鍋", "Shabu-shabu & hot pot"), "c_maguro": ("生本まぐろ", "Bluefin tuna"),
 "c_donabe": ("土鍋ご飯（冬限定・2人前から）", "Clay-pot rice (winter, min. two servings)"), "c_winter": ("冬の一品（冬限定）", "Winter dishes"),
 "c_sumi": ("炭焼き・溶岩焼き", "Charcoal & lava-stone grill"), "c_kago": ("鹿児島の味", "Kagoshima specialities"),
 "c_shime": ("〆・甘味", "To finish"),

 # 個室
 "room_k": ("個室・宴会", "Private rooms & parties"),
 "room_h": ("全席、掘りごたつの個室です。", "Every seat is in a private room."),
 "room_p": ("2名様の部屋から、部屋をつなげた大人数の宴会まで。足を下ろして座れる掘りごたつなので、長い宴会でも楽にお過ごしいただけます。",
            "From a room for two to joined rooms for large parties. Sunken-floor seating lets you sit with your legs down, comfortable even through a long evening."),
 "rt_h": ("個室の種類", "Room types"),
 "rt_c1": ("人数", "Guests"), "rt_c2": ("部屋数", "Rooms"), "rt_c3": ("こんなときに", "Good for"),
 "rt_note": ("部屋数はホットペッパー掲載の内容です。隣り合う個室をつなげて、大人数でもご利用いただけます。人数とレイアウトはお電話でご相談ください。",
             "Room counts are as listed on Hot Pepper. Adjoining rooms can be joined for larger groups. Please call to discuss numbers and layout."),
 "big_h": ("大人数の宴会", "Large parties"),
 "big_p": ("個室をつなげて、会社の忘年会・新年会・歓送迎会にお使いいただけます。200名様規模までご相談ください。人数が決まっていなくても、まずは日にちとおおよその人数をお知らせください。",
           "Rooms are joined for company year-end parties, new-year parties and send-offs. Ask us about groups of up to around 200. Even before numbers are fixed, tell us the date and a rough headcount."),
 "sc_h": ("ご利用の場面", "Occasions"),
 "sc1_h": ("忘年会・歓送迎会", "Year-end parties & send-offs"), "sc1_p": ("飲み放題付きコース3,500円から。鍋なし・鍋ありを選べます。", "Courses with free-flow drinks from ¥3,500, with or without hot pot."),
 "sc2_h": ("接待・会食", "Business dinners"), "sc2_p": ("個室で周りを気にせずお話しいただけます。6,000円・8,000円のコースをご用意しています。", "Talk without being overheard. Courses at ¥6,000 and ¥8,000."),
 "sc3_h": ("観光・出張のお食事", "Travellers"), "sc3_p": ("黒豚しゃぶしゃぶ、きびなご、さつま揚げ、地鶏刺しなど、鹿児島の味を単品で。お二人からどうぞ。", "Kurobuta shabu-shabu, silver-stripe herring, satsuma-age fish cakes and chicken sashimi, à la carte, from two guests."),
 "sc4_h": ("二次会", "After-parties"), "sc4_p": ("21時以降は、個室で150分飲み放題とおつまみ3品の二次会プラン2,500円。", "From 21:00: 150 minutes of free-flow drinks and three snacks in a private room, ¥2,500."),
 "flow_h": ("幹事さまへ：ご予約の流れ", "For organisers: how to book"),
 "flow1": ("日にち・時間・おおよその人数をお電話でお知らせください。", "Call us with the date, time and rough number of guests."),
 "flow2": ("ご予算に合わせてコースをご案内します。しゃぶしゃぶのコースは出汁を二つお選びください。", "We suggest a course for your budget. For shabu-shabu courses, choose two broths."),
 "flow3": ("人数の変更は、分かった時点でお早めにご連絡ください。", "Tell us about changes in numbers as soon as you know."),

 # 店舗情報
 "info_k": ("店舗情報・アクセス", "Hours & access"),
 "info_h": ("天文館通電停から、すぐ。", "Steps from Tenmonkan-dori tram stop."),
 "i_name": ("店名", "Name"), "i_addr": ("住所", "Address"), "i_tel": ("電話", "Phone"),
 "i_hours": ("営業時間", "Hours"), "i_hours_v": ("16:00〜24:00（料理・ドリンクのラストオーダー 23:30）", "16:00–24:00 (last order for food and drinks 23:30)"),
 "i_closed": ("定休日", "Closed"), "i_closed_v": ("なし（年中無休）", "None (open all year)"),
 "i_seats": ("お席", "Seating"), "i_seats_v": ("全席個室（掘りごたつ）。2名・4名・6名・8名の個室", "All private rooms with sunken-floor seating, for 2, 4, 6 or 8 guests"),
 "i_access": ("アクセス", "Access"), "i_access_v": ("鹿児島市電「天文館通」電停から徒歩約2分。フォリス観光ビル天文館の地下1階", "About 2 minutes on foot from Tenmonkan-dori tram stop. Basement floor of Foris Kanko Bldg. Tenmonkan"),
 "i_park": ("駐車場", "Parking"), "i_park_v": ("なし（近くのコインパーキングをご利用ください）", "None (coin parking nearby)"),
 "i_pay": ("お支払い", "Payment"),
 "i_pay_v": ("現金／クレジットカード（VISA・Mastercard・JCB・American Express・Diners Club・Discover・銀聯）／交通系IC・iD・QUICPay・楽天Edy・WAON・nanaco／PayPay・楽天ペイ・d払い・au PAY・メルペイ・Alipay・WeChat Pay",
            "Cash / credit cards (Visa, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay) / transit IC cards, iD, QUICPay / PayPay, Rakuten Pay, d-barai, au PAY, Alipay, WeChat Pay"),
 "map_open": ("地図アプリで開く", "Open in maps"), "map_copy": ("住所をコピー", "Copy address"), "map_copied": ("コピーしました", "Copied"),

 # よくある質問
 "faq_k": ("よくあるご質問", "Questions"),
 "faq_h": ("ご予約の前に。", "Before you book."),

 # 予約
 "rsv_k": ("ご予約", "Reservations"),
 "rsv_h": ("ご予約・ご相談は、お電話で。", "Call us to book."),
 "rsv_p": ("当日のご予約も承ります。人数が多い宴会、ご予算のご相談、出汁の指定も、お電話でお伝えください。受付は営業時間内（16:00〜24:00）です。",
           "Same-day bookings are welcome. Large groups, budgets and broth choices can all be arranged by phone, during opening hours (16:00–24:00)."),
 "rsv_form_h": ("予約リクエストを送る", "Send a reservation request"),
 "rsv_form_p": ("送信の時点ではご予約は確定していません。お席を確認して、メールでお返事します。", "Your booking is not confirmed when you send this. We check availability and reply by email."),
 "f_date": ("ご希望日", "Date"), "f_time": ("時間", "Time"), "f_people": ("人数", "Guests"), "f_course": ("コース", "Course"),
 "f_name": ("お名前", "Name"), "f_email": ("メールアドレス", "Email"), "f_tel": ("電話番号（任意）", "Phone (optional)"),
 "f_note": ("ご要望（出汁の指定、苦手な食材 など）", "Requests (broths, foods to avoid, etc.)"),
 "f_send": ("リクエストを送る", "Send request"), "f_sending": ("送信しています…", "Sending…"),
 "f_err": ("送信できませんでした。お手数ですがお電話でお願いします。", "Could not send. Please call us instead."),
 "f_req": ("入力されていない項目があります。", "Please fill in the required fields."),
 "f_agree": ("入力した内容を、予約の確認のために店舗へ送ることに同意します。", "I agree to send these details to the restaurant to arrange my booking."),
 "sel": ("選んでください", "Select"), "people_unit": ("名", ""), "c_seat": ("席のみ（料理は当日注文）", "Table only (order on the day)"), "c_ask": ("相談して決めたい", "I would like advice"),
 "done_h": ("リクエストを受け付けました。", "Request received."), "done_p": ("お席を確認して、メールでお返事します。お急ぎの場合はお電話ください。", "We will check availability and reply by email. If it is urgent, please call."),
 "foot_note": ("掲載の価格はすべて税込です。", "All prices shown include tax."),
}

# 出汁6種
DASHI = [
 ("かつお香る和風だし", "Bonito dashi"), ("甘辛すき焼きだし", "Sweet-savoury sukiyaki broth"),
 ("太陽のトマトだし", "Tomato broth"), ("かごしま茶だし", "Kagoshima green tea broth"),
 ("旨辛麻辣湯だし", "Spicy mala broth"), ("まろやか鶏白湯だし", "Creamy chicken broth"),
]

# 宴会コース（ホットペッパー掲載 2026-11-26）
COURSES = [
 {"price": 3500, "count": 8, "name": ("お手軽宴会", "Casual party"), "pop": False,
  "n0": ("かごしま地鶏、枕崎産かつおたたき、きびなご", "Local chicken, Makurazaki bonito tataki, silver-stripe herring"),
  "n1": ("黒豚しゃぶしゃぶ、枕崎産かつおたたき、きびなご", "Kurobuta shabu-shabu, Makurazaki bonito tataki, silver-stripe herring")},
 {"price": 4000, "count": 9, "name": ("定番・一品充実", "Classic"), "pop": False,
  "n0": ("前菜3種盛り、枕崎産かつおたたき、きびなご、地鶏", "Three starters, Makurazaki bonito tataki, herring, local chicken"),
  "n1": ("黒豚しゃぶしゃぶ、朝引き地鶏たたき、枕崎産かつおたたき、きびなごのあられ揚げ", "Kurobuta shabu-shabu, chicken tataki, bonito tataki, fried herring")},
 {"price": 4500, "count": 10, "name": ("人気No.1", "Most popular"), "pop": True,
  "n0": ("枕崎産かつお、朝引き地鶏たたき、黒豚と黒毛和牛のメンチカツ", "Makurazaki bonito, chicken tataki, kurobuta and wagyu menchi cutlets"),
  "n1": ("黒豚二種しゃぶしゃぶ、枕崎産かつおたたき、きびなご、朝引き地鶏たたき", "Two cuts of kurobuta shabu-shabu, bonito tataki, herring, chicken tataki")},
 {"price": 5000, "count": 11, "name": ("鹿児島名物", "Kagoshima specialities"), "pop": False,
  "n0": ("八寸、朝引き地鶏たたき、枕崎産かつおたたき、黒豚と黒毛和牛", "Seasonal appetiser plate, chicken tataki, bonito tataki, kurobuta and wagyu"),
  "n1": ("黒豚二種しゃぶしゃぶ、枕崎産かつおたたき、黒豚と黒毛和牛のメンチカツ食べ比べ", "Two cuts of kurobuta shabu-shabu, bonito tataki, kurobuta and wagyu menchi cutlets")},
 {"price": 6000, "count": 12, "name": ("接待・会食", "Business dinner"), "pop": False,
  "n0": ("朝引き地鶏たたき二種、黒豚の角煮、黒毛和牛のメンチカツ", "Two kinds of chicken tataki, braised kurobuta, wagyu menchi cutlet"),
  "n1": ("黒豚三種しゃぶしゃぶ、刺身4種盛り、朝引き地鶏たたき二種", "Three cuts of kurobuta shabu-shabu, four kinds of sashimi, two kinds of chicken tataki")},
 {"price": 8000, "count": 13, "name": ("豪華な宴", "Grand feast"), "pop": False,
  "n0": ("熟成赤身肉のステーキ、刺身5種盛り、地鶏", "Aged lean beef steak, five kinds of sashimi, local chicken"),
  "n1": ("黒牛と黒豚のしゃぶしゃぶ、刺身5種盛り、地鶏", "Kagoshima black beef and kurobuta shabu-shabu, five kinds of sashimi, local chicken")},
]

# 単品（ホットペッパー掲載の税込価格 2026-11-26）
ALC = {
 "c_shabu": [(("鹿児島黒豚の贅沢しゃぶしゃぶ（二色鍋・出汁6種から2つ）1人前", "Kurobuta shabu-shabu, split pot with two broths, per person"), "2,178"),
             (("追加の黒豚", "Extra kurobuta"), "1,408"), (("〆の讃岐うどん／雑炊", "Udon or rice porridge to finish"), "528"),
             (("和牛モツ鍋 1人前", "Wagyu offal hot pot, per person"), "1,628")],
 "c_maguro": [(("【希少部位】生本まぐろのトロ刺し", "Fresh bluefin toro sashimi"), "1,848"),
              (("生本まぐろ・生まぐろのレアステーキ 2種食べ比べ", "Rare steak of two kinds of tuna"), "2,728"),
              (("生まぐろのユッケ", "Tuna yukhoe"), "1,078"), (("生まぐろの山掛け", "Tuna with grated yam"), "1,078"),
              (("鮮魚と生まぐろの贅沢丼", "Fresh fish and tuna rice bowl"), "1,848")],
 "c_donabe": [(("本まぐろ・いくら・うにの贅沢三宝土鍋ご飯", "Bluefin, salmon roe and sea urchin"), "2,748"),
              (("本まぐろ漬けといくらの土鍋ご飯", "Marinated bluefin and salmon roe"), "2,198"),
              (("本まぐろ漬けの土鍋ご飯", "Marinated bluefin"), "1,868"),
              (("本まぐろ中落ちのねぎとろ土鍋ご飯", "Minced bluefin with spring onion"), "1,648"),
              (("黒毛和牛の土鍋ご飯", "Wagyu beef"), "2,528"), (("かごしま黒豚の土鍋ご飯", "Kagoshima kurobuta"), "1,758"),
              (("薩摩地鶏そぼろと冬ごぼうの土鍋ご飯", "Satsuma chicken mince and winter burdock"), "1,428")],
 "c_winter": [(("じゅわっと熱々 黒豚つくねの鉄板焼き", "Sizzling kurobuta meatball"), "1,098"),
              (("とろとろ 黒豚軟骨の味噌煮", "Miso-braised kurobuta cartilage"), "1,098"),
              (("かごしま黒豚のミルフィーユ一口かつ", "Layered kurobuta cutlet bites"), "1,428"),
              (("牡蠣のカンカン焼き 殻付き4個", "Steamed oysters in the shell, four"), "2,198"),
              (("大粒牡蠣フライ 自家製タルタル", "Fried oysters with house tartare"), "1,098")],
 "c_sumi": [(("炭火 カツオのたたき", "Charcoal-seared bonito tataki"), "1,078"),
            (("地鶏の豪快焼き", "Grilled local chicken"), "1,628"),
            (("鹿児島県産地鶏の溶岩焼き", "Kagoshima chicken on lava stone"), "1,518"),
            (("鹿児島県産黒毛和牛の溶岩焼き", "Kagoshima wagyu on lava stone"), "2,398"),
            (("30日間熟成国産牛赤身の炭焼き", "30-day aged lean beef, charcoal-grilled"), "2,178")],
 "c_kago": [(("枕崎直送 きびなごのお造り", "Silver-stripe herring sashimi from Makurazaki"), "1,078"),
            (("薩摩地鶏刺し", "Satsuma chicken sashimi"), "1,078"), (("さつま揚げの盛り合わせ", "Assorted satsuma-age fish cakes"), "1,078"),
            (("黒豚の角煮", "Braised kurobuta"), "1,078"), (("黒豚のメンチカツ", "Kurobuta menchi cutlet"), "1,408"),
            (("鮮魚のお造り刺身3種盛り", "Three kinds of sashimi"), "1,848")],
 "c_shime": [(("黒毛和牛の贅沢茶漬け", "Wagyu ochazuke"), "858"), (("鮭茶漬け／明太茶漬け", "Salmon or pollock-roe ochazuke"), "638"),
             (("黒蜜添えとろとろわらび餅", "Warabi-mochi with brown sugar syrup"), "638"),
             (("知覧茶の抹茶とほうじ茶薫るアイス食べ比べ", "Chiran matcha and hojicha ice cream"), "638")],
}

ROOMS = [
 (("2名様", "2 guests"), "1", ("お二人でのお食事、デート", "Dinner for two")),
 (("4名様", "4 guests"), "2", ("ご家族、少人数の飲み会、接待", "Families, small gatherings, business dinners")),
 (("6名様", "6 guests"), "14", ("職場の飲み会、女子会、誕生日", "Work gatherings, birthdays")),
 (("8名様", "8 guests"), "6", ("部署の宴会。つなげて大人数に", "Team parties; joined for larger groups")),
]

FAQ = [
 (("個室はありますか。", "Do you have private rooms?"),
  ("全席が掘りごたつの完全個室です。2名様・4名様・6名様・8名様の個室があり、隣の部屋とつなげて大人数でもご利用いただけます。",
   "Every seat is in a private room with sunken-floor seating. We have rooms for 2, 4, 6 and 8 guests, and adjoining rooms can be joined for larger groups.")),
 (("大人数の宴会はできますか。", "Can you host large parties?"),
  ("個室をつなげて対応します。200名様規模までご相談ください。日にちとおおよその人数をお電話でお知らせください。",
   "Yes, by joining rooms. Ask us about groups of up to around 200. Please call with the date and a rough headcount.")),
 (("黒豚しゃぶしゃぶの出汁は選べますか。", "Can we choose the broth for shabu-shabu?"),
  ("かつお香る和風だし、甘辛すき焼きだし、太陽のトマトだし、かごしま茶だし、旨辛麻辣湯だし、まろやか鶏白湯だしの六種から二つを選べます。二色鍋でお出しします。単品は1人前2,178円（税込）、2人前からです。",
   "Choose two of six: bonito, sukiyaki, tomato, Kagoshima green tea, spicy mala and creamy chicken. They are served in a split pot. À la carte it is ¥2,178 per person (tax incl.), minimum two servings.")),
 (("コースはいくらからですか。", "How much are the courses?"),
  ("飲み放題付きの宴会コースが3,500円・4,000円・4,500円・5,000円・6,000円・8,000円（税込・お一人様）です。それぞれ鍋なしと鍋ありを選べます。",
   "Party courses with free-flow drinks are ¥3,500, ¥4,000, ¥4,500, ¥5,000, ¥6,000 and ¥8,000 per person (tax incl.), each with or without hot pot.")),
 (("飲み放題だけの利用はできますか。", "Can we have free-flow drinks without a course?"),
  ("単品飲み放題（プレミアム・120分）が2,000円（税込）です。料理はお好きな単品をご注文ください。",
   "Yes. Premium free-flow drinks for 120 minutes are ¥2,000 (tax incl.); order food à la carte.")),
 (("当日でも予約できますか。", "Can we book on the day?"),
  ("承ります。お電話（099-248-9242）でお席をご確認ください。", "Yes. Please call 099-248-9242 to check availability.")),
 (("最寄りの電停と駐車場を教えてください。", "Where is the nearest tram stop? Is there parking?"),
  ("鹿児島市電「天文館通」電停から徒歩約2分、フォリス観光ビル天文館の地下1階です。駐車場はありませんので、近くのコインパーキングをご利用ください。",
   "About 2 minutes on foot from Tenmonkan-dori tram stop, on the basement floor of Foris Kanko Bldg. Tenmonkan. We have no car park; please use coin parking nearby.")),
 (("クレジットカードやQRコード決済は使えますか。", "Do you accept cards and QR payments?"),
  ("主なクレジットカード、交通系IC、PayPay・楽天ペイ・d払い・au PAY、Alipay・WeChat Payをお使いいただけます。",
   "We accept major credit cards, transit IC cards, PayPay, Rakuten Pay, d-barai, au PAY, Alipay and WeChat Pay.")),
]

ALT = {
 "shabu": ("二色鍋で味わう鹿児島黒豚のしゃぶしゃぶ", "Kagoshima kurobuta shabu-shabu in a split pot"),
 "toro": ("生本まぐろのトロ刺し", "Fresh bluefin toro sashimi"),
 "steak": ("生本まぐろと生まぐろのレアステーキ 2種食べ比べ", "Rare steak of two kinds of tuna"),
 "donabe": ("本まぐろ・いくら・うにの贅沢三宝土鍋ご飯", "Clay-pot rice with bluefin, salmon roe and sea urchin"),
 "buta": ("かごしま黒豚の土鍋ご飯", "Clay-pot rice with Kagoshima kurobuta"),
}
