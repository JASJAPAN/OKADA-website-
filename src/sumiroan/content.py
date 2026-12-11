# -*- coding: utf-8 -*-
"""炭炉庵 天文館店 サイトの文言と店舗データ。言語順は (ja, en)。
事実の出どころ：ホットペッパー・ぐるなび掲載（2026-11-26 時点）と、店内の冬単品メニュー（2026-11-22 印刷用）。
媒体同士で食い違う項目（席数・喫煙・最寄りからの時間）は、確認がとれるまで控えめに書くか載せない。"""

LANGS = ["ja", "en"]
LANG_LABEL = {"ja": "日本語", "en": "English"}
HTML_LANG = {"ja": "ja", "en": "en"}

SITE_URL = "https://sumiroan.jp"   # 独自ドメイン（XServerドメインで取得、Netlify で公開）
INDEXNOW_KEY = "9247bf464a45dfb25dfc28ba1fe7a69d"   # IndexNow（Bing などへ更新を知らせる）の鍵
VERIFY = {f"{INDEXNOW_KEY}.txt": INDEXNOW_KEY,
          "googlea1df947509643387.html": "google-site-verification: googlea1df947509643387.html",   # Search Console の所有確認（消さない）
          }   # 仮のアドレス（netlify.app）を独自ドメインへ転送（2026-12-07 HTTPS 発行後に戻した）
VERIFY["_redirects"] = "https://sumiroan.netlify.app/* https://sumiroan.jp/:splat 301!\n"
API_URL = ""  # 予約リクエストの受け口（全店共通）。空の間はフォームを出さず、電話の案内だけを出す
STORE_ID = "sumiroan"
TEL = "099-248-9242"
TEL_INTL = "+81-99-248-9242"
MAP_Q = "https://www.google.com/maps/search/?api=1&query=%E7%82%AD%E7%82%89%E5%BA%B5+%E5%A4%A9%E6%96%87%E9%A4%A8%E5%BA%97+%E9%B9%BF%E5%85%90%E5%B3%B6%E5%B8%82%E6%9D%B1%E5%8D%83%E7%9F%B3%E7%94%BA1-26"
MEDIA = [("ホットペッパーグルメ", "https://www.hotpepper.jp/strJ003474520/"),
         ("ぐるなび", "https://r.gnavi.co.jp/1428n7px0000/"),
         ("食べログ", "https://tabelog.com/kagoshima/A4601/A460101/46017685/"),
         ("ヒトサラ", "https://hitosara.com/0020007868/"),
         ("Retty", "https://retty.me/area/PRE46/ARE143/SUB14301/100001772233/"),
         ("Instagram", "https://www.instagram.com/sumiroan317/")]
SAME_AS = [u for _, u in MEDIA]

STORE = {
    "name": ("炭炉庵 天文館店", "Sumiroan Tenmonkan"),
    "kana": "すみろあん",
    "full": "完全個室居酒屋 黒豚しゃぶしゃぶと生本まぐろ 炭炉庵 天文館店",
    "tag": ("黒豚しゃぶしゃぶと生本まぐろ ｜ 天文館の居酒屋", "Kurobuta shabu-shabu & fresh bluefin tuna ｜ Private-room izakaya"),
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
 "d_course": ("炭炉庵 天文館店のコースと料理。冬の宴会コースは飲み放題付き3,500円〜9,000円。黒豚しゃぶしゃぶは4,500円から、生本まぐろは5,000円から入ります。牡蠣づくしコース7,000円も。黒豚しゃぶしゃぶ1人前2,178円、生本まぐろ、冬限定の土鍋ご飯7種の価格も掲載。",
              "Courses and dishes at Sumiroan Tenmonkan. Winter party courses with free-flow drinks from ¥3,500 to ¥9,000; kurobuta shabu-shabu from ¥4,500, bluefin from ¥5,000; oyster course ¥7,000. Kurobuta shabu-shabu ¥2,178 per person, bluefin tuna dishes and seven winter clay-pot rice dishes."),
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
 "p2_n": ("二次会プラン（金・土・祝前日の21時以降）", "After-party plan (Fri, Sat & eve of holidays, from 21:00)"),
 "p2_d": ("個室で150分の飲み放題（ビール含む）と、おつまみ3品（枝豆・唐揚げ・フライドポテト）。料金はお電話でお問い合わせください。", "150 minutes of free-flow drinks (beer included) in a private room with edamame, fried chicken and fries. Please call for the price."),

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
 "sc2_h": ("接待・会食", "Business dinners"), "sc2_p": ("個室で周りを気にせずお話しいただけます。生本まぐろ中トロ入りの6,000円、大トロとA5黒毛和牛の9,000円のコースがあります。", "Talk without being overheard. Courses at ¥6,000 (bluefin toro) and ¥9,000 (fatty toro and A5 wagyu)."),
 "sc3_h": ("観光・出張のお食事", "Travellers"), "sc3_p": ("黒豚しゃぶしゃぶ、きびなご、さつま揚げ、地鶏刺しなど、鹿児島の味を単品で。お二人からどうぞ。", "Kurobuta shabu-shabu, silver-stripe herring, satsuma-age fish cakes and chicken sashimi, à la carte, from two guests."),
 "sc4_h": ("二次会", "After-parties"), "sc4_p": ("金・土・祝前日の21時以降は、個室で150分飲み放題とおつまみ3品の二次会プラン。単品飲み放題（120分2,000円）もあります。", "Fri, Sat and holiday eves from 21:00: 150 minutes of drinks with three snacks. Drinks-only (120 min, ¥2,000) any day."),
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

# 宴会コース（ホットペッパー各コース詳細 2026-11-26 更新分。2026年冬コース）
# maguro: お造りのまぐろ / n0: 鍋なしの主な皿と〆 / n1: 鍋ありの鍋と〆 / hi: その価格で増える主な皿
COURSES = [
 {"price": 3500, "count": 11, "name": ("お手軽宴会", "Casual party"), "pop": False, "days": ("金・土・祝前日はご利用いただけません", "Not available Fri, Sat or the eve of a holiday"),
  "maguro": ("なし（枕崎産かつおのたたき）", "None (Makurazaki bonito tataki)"),
  "n0": ("黒豚つくねの鉄板焼き／〆 冬の彩り混ぜご飯", "Kurobuta meatball on a hot plate / mixed rice"),
  "n1": ("和牛もつ鍋／〆 讃岐うどん", "Wagyu offal hot pot / udon"),
  "hi": ("薩摩地鶏のたたき、前菜3種、若鶏のパリパリ皮揚げ", "Satsuma chicken tataki, three starters, crispy chicken skin")},
 {"price": 4000, "count": 11, "name": ("定番・一品充実", "Classic"), "pop": False, "days": ("毎日", "Every day"),
  "maguro": ("なし（冬の鮮魚 お造り2種）", "None (two kinds of winter sashimi)"),
  "n0": ("黒豚つくねの鉄板焼き／〆 薩摩地鶏そぼろと冬ごぼうの土鍋ご飯", "Kurobuta meatball / clay-pot rice with chicken and burdock"),
  "n1": ("和牛もつ鍋／〆 讃岐うどん", "Wagyu offal hot pot / udon"),
  "hi": ("お造り2種、薩摩地鶏のたたき、若鶏の唐揚げ", "Two kinds of sashimi, chicken tataki, fried chicken")},
 {"price": 4500, "count": 12, "name": ("炭炉庵のおすすめ", "Our recommendation"), "pop": True, "days": ("毎日", "Every day"),
  "maguro": ("生まぐろ（冬の鮮魚とお造り3種）", "Fresh tuna (three kinds of sashimi)"),
  "n0": ("黒豚つくねの鉄板焼き／〆 本まぐろ中落ちのねぎとろ土鍋ご飯", "Kurobuta meatball / clay-pot rice with minced bluefin"),
  "n1": ("選べる鍋：鹿児島県産黒豚2種（ロース・バラ）のしゃぶしゃぶ または 和牛もつ鍋／〆 讃岐うどん", "Choice: kurobuta shabu-shabu (loin & belly) or wagyu offal hot pot / udon"),
  "hi": ("黒豚しゃぶしゃぶを選べるのはこの価格から。黒豚軟骨の味噌煮", "Kurobuta shabu-shabu from this price. Miso-braised kurobuta cartilage")},
 {"price": 5000, "count": 12, "name": ("鹿児島名物", "Kagoshima specialities"), "pop": False, "days": ("毎日", "Every day"),
  "maguro": ("生本まぐろ 赤身（冬の鮮魚とお造り3種）", "Fresh bluefin, lean (three kinds of sashimi)"),
  "n0": ("若鶏もも肉の豪快焼き／〆 選べる土鍋ご飯（本まぐろ漬け／鹿児島県産黒豚）", "Grilled chicken thigh / clay-pot rice: bluefin or kurobuta"),
  "n1": ("選べる鍋：黒豚2種のしゃぶしゃぶ または 和牛もつ鍋／〆 讃岐うどん", "Choice: kurobuta shabu-shabu or wagyu offal hot pot / udon"),
  "hi": ("生本まぐろはこの価格から。薩摩地鶏刺しの食べ比べ、黒豚のミルフィーユ一口かつ", "Bluefin from this price. Two cuts of chicken sashimi, layered kurobuta cutlet")},
 {"price": 6000, "count": 13, "name": ("接待・会食", "Business dinner"), "pop": False, "days": ("毎日", "Every day"),
  "maguro": ("生本まぐろ 赤身と中トロ、生まぐろの山掛け いくらのせ", "Bluefin lean and medium-fatty toro; tuna with grated yam and roe"),
  "n0": ("薩摩地鶏もも肉の溶岩焼き／〆 選べる土鍋ご飯（本まぐろ漬けといくら／黒豚といくら）", "Chicken on lava stone / clay-pot rice: bluefin or kurobuta, with roe"),
  "n1": ("選べる鍋：黒豚3種（ロース・バラ・肩ロース）のしゃぶしゃぶ または 和牛もつ鍋／〆 讃岐うどん", "Choice: three-cut kurobuta shabu-shabu or wagyu offal hot pot / udon"),
  "hi": ("薩摩地鶏と冬野菜の天ぷら、溶岩焼き", "Chicken and winter vegetable tempura, lava-stone grill")},
 {"price": 9000, "count": 14, "name": ("豪華な宴", "Grand feast"), "pop": False, "days": ("毎日", "Every day"),
  "maguro": ("生本まぐろ 赤身・中トロ・大トロ、生まぐろのユッケ うにのせ", "Bluefin lean, medium and fatty toro; tuna yukhoe with sea urchin"),
  "n0": ("A5黒毛和牛の炙り焼き／〆 選べる土鍋ご飯（本まぐろ・いくら・うにの贅沢三宝／A5黒毛和牛ステーキ）", "Seared A5 wagyu / clay-pot rice: bluefin, roe and urchin, or A5 wagyu steak"),
  "n1": ("鹿児島黒牛と黒豚のしゃぶしゃぶ（牛豚食べ比べ）", "Kagoshima black beef and kurobuta shabu-shabu"),
  "hi": ("特選黒毛和牛の炙り肉寿司、黒豚の温しゃぶサラダ", "Seared wagyu sushi, warm kurobuta shabu salad")},
 {"price": 7000, "count": 13, "name": ("牡蠣づくし", "Oyster course"), "pop": False, "days": ("毎日", "Every day"), "kaki": True,
  "maguro": ("生本まぐろ 赤身（冬の鮮魚とお造り3種）", "Fresh bluefin, lean (three kinds of sashimi)"),
  "n0": ("牡蠣の酒蒸し・牡蠣フライ・味噌バター焼き・カンカン焼き", "Steamed, fried, miso-butter and in-shell oysters"),
  "n1": ("牡蠣と黒豚の出汁しゃぶ（かつお香る和風だし）／〆 牡蠣の炊き込み土鍋ご飯 いくらのせ", "Oyster and kurobuta shabu-shabu / oyster clay-pot rice with roe"),
  "hi": ("鍋なし・鍋ありの区別はなく、この1種類です", "One version only")},
]

# すべてのコースに共通する条件（ホットペッパー各コース詳細）
COURSE_RULES = [
 ("2名様から。飲み放題付き（プレミアム飲み放題、ビールを含みます）。個室をご用意します。", "From two guests. Premium free-flow drinks (beer included) and a private room."),
 ("ご利用時間は、日〜木・祝日が3時間、金・土・祝前日は2時間です。飲み放題のラストオーダーは終了30分前です。", "You may stay 3 hours Sunday to Thursday and on holidays, 2 hours on Friday, Saturday and the night before a holiday. Last drink order 30 minutes before the end."),
 ("＋500円でプラチナ飲み放題（角ハイボール、ご当地サワー、富乃宝山 など）に変更できます。＋500円で飲み放題を1時間延長できます（混み具合によりお受けできない日があります）。", "+¥500 upgrades to the platinum drinks list; +¥500 adds one more hour (not always available when busy)."),
 ("料理だけ（飲み放題なし）のご利用は、各コースから1,000円引きです。", "Food only (no free-flow drinks): ¥1,000 less than each course price."),
 ("12月26日〜1月3日は、年末年始料金として＋500円をいただきます。", "From 26 December to 3 January a year-end surcharge of ¥500 applies."),
 ("請求書払いも承ります。お電話でご相談ください。", "Payment by invoice is available; please ask by phone."),
]

CANCEL = [
 ("通常のご予約", "前日まで：コース料金の50%／当日：100%", "Standard", "Up to the day before: 50% of the course price / on the day: 100%"),
 ("10名様以上", "7日前まで：50%／当日：100%", "10 guests or more", "Up to 7 days before: 50% / on the day: 100%"),
 ("貸切", "20日前まで：60%／10日前以降：100%", "Private hire of the restaurant", "Up to 20 days before: 60% / from 10 days before: 100%"),
 ("お席のみのご予約", "お一人様4,000円として計算します", "Table-only bookings", "Calculated at ¥4,000 per person"),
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
 (("8名様", "8 guests"), "6", ("部署の飲み会、接待", "Team gatherings, business dinners")),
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


# ---------------------------------------------------------------- ChatGPTとの壁打ち（2026-11-26）で直した文言
T.update({
 "hero_k": ("鹿児島・天文館の居酒屋", "Izakaya in Tenmonkan, Kagoshima"),
 "hero_name": ("炭炉庵（すみろあん）天文館店", "Sumiroan Tenmonkan"),
 "hero_p": ("六つの出汁から二つを選ぶ、鹿児島県産黒豚のしゃぶしゃぶ。生の本まぐろ、冬は土鍋ご飯。全席が掘りごたつの個室です。天文館通電停のすぐそば、フォリス観光ビル天文館の地下1階。",
            "Kagoshima kurobuta pork shabu-shabu with two broths chosen from six, fresh bluefin tuna, and clay-pot rice in winter. Every seat is in a private room with sunken-floor seating. By Tenmonkan-dori tram stop, basement of Foris Kanko Bldg. Tenmonkan."),
 "lad_h": ("飲み放題付きの宴会コース（税込・お一人様）", "Party courses with free-flow drinks (per person, tax incl.)"),
 "lad1": ("コースは", "Courses from"), "lad1_v": ("3,500円から", "¥3,500"), "lad1_n": ("金・土・祝前日は4,000円から", "¥4,000 on Fri, Sat & holiday eves"),
 "lad2": ("黒豚しゃぶしゃぶが入るのは", "Kurobuta shabu-shabu from"), "lad2_v": ("4,500円から", "¥4,500"), "lad2_n": ("鍋ありのコースで選べます", "in the hot-pot version"),
 "lad3": ("生本まぐろが入るのは", "Fresh bluefin from"), "lad3_v": ("5,000円から", "¥5,000"), "lad3_n": ("お造りに入ります", "in the sashimi"),
 "f2_v": ("全席 掘りごたつの個室", "All private rooms, sunken-floor seating"),
 "f3_k": ("宴会コース", "Party courses"), "f3_v": ("3,500円〜9,000円（飲み放題付・税込）", "¥3,500–¥9,000 with free-flow drinks"),
 "def_k": ("炭炉庵について", "About Sumiroan"),
 "def_p": ("炭炉庵（すみろあん）天文館店は、鹿児島市・天文館のフォリス観光ビル天文館 地下1階にある居酒屋です。全席が掘りごたつの個室で、2名様から宴会まで利用できます。名物は、六種の出汁から二つを選ぶ鹿児島県産黒豚のしゃぶしゃぶ（単品は1人前2,178円・2人前から）と生本まぐろ。冬は土鍋ご飯もあります。飲み放題付きの宴会コースは3,500円から9,000円（税込）で、黒豚しゃぶしゃぶは4,500円から、生本まぐろは5,000円からのコースに入ります。営業は16時から24時、年中無休。市電「天文館通」電停のすぐそばです。",
           "Sumiroan Tenmonkan is an izakaya on the basement floor of Foris Kanko Bldg. Tenmonkan in Kagoshima City. Every seat is in a private room with sunken-floor seating, for two guests up to large parties. It is known for Kagoshima kurobuta pork shabu-shabu with two broths chosen from six (¥2,178 per person à la carte, minimum two) and fresh bluefin tuna, plus clay-pot rice in winter. Party courses with free-flow drinks cost ¥3,500 to ¥9,000 including tax; kurobuta shabu-shabu is included from ¥4,500 and bluefin from ¥5,000. Open 16:00 to 24:00 every day, by Tenmonkan-dori tram stop."),
 "course_h": ("冬の宴会コース。飲み放題付きで3,500円から。", "Winter party courses with free-flow drinks, from ¥3,500."),
 "course_p": ("価格ごとに「鍋なし」と「鍋あり」があり、品数と価格は同じです。違いは、お造りのまぐろと、鍋の種類、〆のご飯です。",
              "Each price comes with or without hot pot, at the same price and number of dishes. What changes is the tuna in the sashimi, the kind of hot pot and the rice to finish."),
 "th_price": ("料金・品数", "Price & dishes"), "th_maguro": ("お造り", "Sashimi"), "th_nabe1": ("鍋あり", "With hot pot"),
 "th_nabe0": ("鍋なし（主な料理・〆）", "Without hot pot"), "th_cond": ("このコースの条件", "Conditions"), "th_hi": ("主な料理", "Highlights"),
 "rules_h": ("すべてのコースに共通", "For every course"),
 "kaki_h": ("冬限定　牡蠣づくしコース", "Winter oyster course"),
 "cancel_h": ("キャンセル・人数変更", "Cancellations and changes"),
 "cancel_p": ("ご人数の変更は、お早めにお電話でお知らせください。", "Please call us as early as possible if your numbers change."),
 "course_note": ("料理は仕入れにより変わることがあります。単品でご利用の場合は、お一人様580円（税抜・税込638円）のお通しをお出しします。コースのお客様には、お通し代はかかりません。", "Dishes may change with supply. À la carte guests receive an otoshi starter at ¥580 per person excl. tax (¥638 incl. tax); no charge with a course."),
 "room_p": ("2名様から8名様までの個室があります。9名様以上の宴会は、全員が同じ部屋で過ごせるか、部屋割りがどうなるかを確かめてご案内します。足を下ろして座れる掘りごたつです。",
            "Rooms seat 2 to 8 guests. For 9 or more, we check whether everyone can be in one room and how the rooms will be arranged. All rooms have sunken-floor seating."),
 "rt_note": ("部屋数はホットペッパー掲載の内容です。", "Room counts are as listed on Hot Pepper."),
 "big_h": ("9名様以上の宴会", "Parties of 9 or more"),
 "big_p": ("ご希望の日時と人数、「全員同じ部屋がよい」か「部屋が分かれてもよい」かをお知らせください。空き状況を確かめて、使える部屋と部屋割りをご案内します。人数が決まっていなくても、おおよその人数でご相談いただけます。",
           "Tell us the date, time and number of guests, and whether everyone must be in one room or separate rooms are fine. We check availability and tell you which rooms we can offer. A rough headcount is fine to start."),
 "tier1_h": ("2〜8名様", "2 to 8 guests"), "tier1_p": ("2名・4名・6名・8名用の掘りごたつ個室から、人数に合うお部屋をご用意します。", "We prepare a room for 2, 4, 6 or 8 to suit your group."),
 "tier2_h": ("9名様以上", "9 guests or more"), "tier2_p": ("全員同じ部屋でのご利用ができるか、部屋割りを確かめてご案内します。お電話でご相談ください。", "We check whether one room is possible and how rooms will be split. Please call."),
 "i_smoke": ("喫煙", "Smoking"), "i_smoke_v": ("喫煙できる席については、ご予約の前にお問い合わせください。", "Please ask about smoking when you book."),
 "i_otoshi": ("お通し", "Otoshi (small starter)"), "i_otoshi_v": ("単品でご利用の場合、お一人様580円（税抜・税込638円）。コースのお客様はかかりません。", "À la carte: ¥580 per person excl. tax (¥638 incl. tax). No charge with a course."),
 "f_room": ("お部屋の希望（9名様以上）", "Room preference (9 or more)"), "f_room1": ("全員同じ部屋がよい", "Everyone in one room"), "f_room2": ("部屋が分かれてもよい", "Separate rooms are fine"),
 "rsv_p": ("当日のご予約も承ります。宴会の人数や部屋割り、ご予算、出汁の指定も、お電話でご相談ください。受付は営業時間内（16:00〜24:00）です。",
           "Same-day bookings are welcome. Call us about group size, rooms, budget and broth choices, during opening hours (16:00–24:00)."),
 "sc1_p": ("飲み放題付きコース3,500円から（金・土・祝前日は4,000円から）。鍋なし・鍋ありを選べます。", "Courses with free-flow drinks from ¥3,500 (¥4,000 on Fri, Sat and holiday eves), with or without hot pot."),
})

FAQ = [
 (("個室はありますか。", "Do you have private rooms?"),
  ("全席が掘りごたつの個室です。2名様・4名様・6名様・8名様用のお部屋があります。", "Every seat is in a private room with sunken-floor seating, for 2, 4, 6 or 8 guests.")),
 (("9名以上の宴会はできますか。全員同じ部屋に入れますか。", "Can 9 or more of us eat together in one room?"),
  ("9名様以上のご宴会もご相談を承ります。ご希望の日時と人数をお知らせください。同じお部屋でのご利用ができるか、部屋割りがどうなるかを確かめてからご案内します。",
   "Yes, we host larger groups. Whether everyone can be in one room depends on the date and numbers; please call and we will check.")),
 (("黒豚しゃぶしゃぶは、いくらで食べられますか。", "How much is the kurobuta shabu-shabu?"),
  ("単品は1人前2,178円（税込）、2人前からです。飲み放題付きのコースでは、4,500円・5,000円・6,000円の「鍋あり」で黒豚しゃぶしゃぶを選べます（指定がなければ黒豚しゃぶしゃぶでご用意します）。3,500円・4,000円の鍋ありは和牛もつ鍋です。9,000円の鍋ありは鹿児島黒牛と黒豚のしゃぶしゃぶです。",
   "À la carte it is ¥2,178 per person (tax incl.), minimum two servings. With free-flow drinks, the hot-pot versions of the ¥4,500, ¥5,000 and ¥6,000 courses let you choose it; the ¥3,500 and ¥4,000 hot-pot courses use wagyu offal hot pot; the ¥9,000 hot-pot course has black beef and kurobuta shabu-shabu.")),
 (("しゃぶしゃぶの出汁は選べますか。", "Can we choose the broth?"),
  ("かつお香る和風だし、甘辛すき焼きだし、太陽のトマトだし、かごしま茶だし、旨辛麻辣湯だし、まろやか鶏白湯だしの六種から二つを選び、二色鍋でお出しします。",
   "Choose two of six (bonito, sukiyaki, tomato, Kagoshima green tea, spicy mala, creamy chicken), served in a split pot.")),
 (("生本まぐろが入るコースはどれですか。", "Which courses include fresh bluefin?"),
  ("5,000円以上のコースと、牡蠣づくしコース（7,000円）のお造りに入ります。6,000円は赤身と中トロ、9,000円は赤身・中トロ・大トロです。4,500円のお造りは生まぐろです。",
   "Courses from ¥5,000, and the ¥7,000 oyster course. ¥6,000 has lean and medium toro, ¥9,000 adds fatty toro. The ¥4,500 course uses fresh tuna (not bluefin).")),
 (("コースの料金と利用時間を教えてください。", "What do the courses cost, and how long can we stay?"),
  ("飲み放題付きで3,500円・4,000円・4,500円・5,000円・6,000円・9,000円、牡蠣づくし7,000円（税込・お一人様・2名様から）。3,500円は金・土・祝前日はご利用いただけません。お席は原則3時間制で、金曜・土曜・祝前日は2時間制です。12月26日〜1月3日は各コースお一人様＋500円です。",
   "¥3,500, ¥4,000, ¥4,500, ¥5,000, ¥6,000, ¥9,000 and the ¥7,000 oyster course, with free-flow drinks (per person, tax incl., from two guests). The ¥3,500 course is not available on Fri, Sat or the eve of a holiday. You may stay 3 hours Sun–Thu and holidays, 2 hours Fri, Sat and holiday eves.")),
 (("飲み放題だけの利用はできますか。", "Can we order free-flow drinks only?"),
  ("単品飲み放題（120分・ビールを含む）が2,000円（税込）です。料理はお好きな単品をご注文ください。", "Yes: 120 minutes, beer included, ¥2,000 (tax incl.). Order food à la carte.")),
 (("当日でも予約できますか。", "Can we book on the day?"),
  ("お席が空いていれば承ります。お電話（099-248-9242）でご確認ください。", "Yes, when a room is free. Please call 099-248-9242.")),
 (("最寄りの電停と駐車場を教えてください。", "Nearest tram stop and parking?"),
  ("鹿児島市電「天文館通」電停のすぐそば、フォリス観光ビル天文館の地下1階です。駐車場はありませんので、近くのコインパーキングをご利用ください。",
   "Right by Tenmonkan-dori tram stop, on the basement floor of Foris Kanko Bldg. Tenmonkan. No car park; please use coin parking nearby.")),
 (("クレジットカードやQRコード決済は使えますか。", "Do you accept cards and QR payments?"),
  ("主なクレジットカード、交通系IC、PayPay・楽天ペイ・d払い・au PAY、Alipay・WeChat Payをお使いいただけます。請求書払いもご相談ください。",
   "Major credit cards, transit IC cards, PayPay, Rakuten Pay, d-barai, au PAY, Alipay and WeChat Pay. Invoice payment on request.")),
]
T["clist_h"] = ("冬の宴会コース　全7種", "All seven winter courses")

# 3回目の壁打ちを反映
T.update({
 "lad1": ("飲み放題付き宴会コース", "Party courses with free-flow drinks"), "lad1_v": ("3,500円から", "from ¥3,500"), "lad1_n": ("金・土・祝前日は4,000円から", "¥4,000 on Fri, Sat & holiday eves"),
 "lad2": ("黒豚しゃぶを選べる飲み放題付きコース", "Courses with kurobuta shabu-shabu"), "lad2_v": ("4,500円から", "from ¥4,500"), "lad2_n": ("鍋ありのコースで黒豚しゃぶを選んだ場合", "when you choose it in the hot-pot version"),
 "lad3": ("生本まぐろ入りの飲み放題付きコース", "Courses with fresh bluefin"), "lad3_v": ("5,000円から", "from ¥5,000"), "lad3_n": ("お造りに入ります", "in the sashimi"),
 "lad_note": ("税込・お一人様・2名様から。12月26日〜1月3日は各コースお一人様＋500円です。", "Per person, tax incl., from two guests. +¥500 per person from 26 Dec to 3 Jan."),
 "def_p": ("炭炉庵（すみろあん）天文館店は、鹿児島市・天文館のフォリス観光ビル天文館 地下1階にある居酒屋です。名物は鹿児島県産黒豚のしゃぶしゃぶと生本まぐろで、全席が掘りごたつの個室です。黒豚しゃぶしゃぶは、六種の出汁から二つを選ぶ二色鍋です。飲み放題付きの宴会コースは2名様から、3,500円（税込・お一人様、金・土・祝前日は4,000円）からあります。大人数の宴会は、同じ部屋でのご利用ができるかと部屋割りを確かめてご案内します。市電「天文館通」電停のすぐそばで、営業時間は16時から24時、定休日はありません。",
           "Sumiroan Tenmonkan is an izakaya on the basement floor of Foris Kanko Bldg. Tenmonkan in Kagoshima City. It is known for Kagoshima kurobuta pork shabu-shabu and fresh bluefin tuna, and every seat is in a private room with sunken-floor seating. The shabu-shabu comes in a split pot with two broths chosen from six. Party courses with free-flow drinks are available from two guests, from ¥3,500 per person including tax (¥4,000 on Fridays, Saturdays and the eve of holidays). For large groups we check whether one room is possible and how rooms will be arranged. By Tenmonkan-dori tram stop; open 16:00 to 24:00 with no closing day."),
 "cancel_p": ("ご人数の変更は、お早めにお電話でお知らせください。", "Please call us as early as possible if your numbers change."),
})
COURSE_RULES[1] = ("コースのお席の時間は、日〜木・祝日が3時間、金・土・祝前日が2時間です。飲み放題のラストオーダーは、お席の終了30分前です。",
                   "Course table time is 3 hours Sunday to Thursday and on holidays, 2 hours on Friday, Saturday and the eve of a holiday. Last drink order 30 minutes before your table time ends.")

# 4回目の壁打ちを反映（title・description）
T.update({
 "t_top": ("炭炉庵（すみろあん）天文館店【公式】｜黒豚しゃぶと生本まぐろの居酒屋", "Sumiroan Tenmonkan (official) | Kurobuta shabu-shabu & bluefin izakaya in Kagoshima"),
 "d_top": ("鹿児島・天文館の居酒屋、炭炉庵 天文館店の公式サイト。鹿児島県産黒豚のしゃぶしゃぶは、六種の出汁から二つを選ぶ二色鍋。生本まぐろの料理もご用意しています。全席掘りごたつの個室。天文館通電停すぐ、フォリス観光ビル天文館 地下1階。16時〜24時、無休。",
           "Official site of Sumiroan, an izakaya in Tenmonkan, Kagoshima. Kagoshima kurobuta shabu-shabu in a split pot with two broths chosen from six, and fresh bluefin tuna. Every seat is in a private room with sunken-floor seating. By Tenmonkan-dori tram stop, basement of Foris Kanko Bldg. Open 16:00–24:00 daily."),
 "t_course": ("黒豚しゃぶ・飲み放題付き宴会コースと料理｜炭炉庵 天文館店【公式】", "Party courses & menu | Sumiroan Tenmonkan (official)"),
 "d_course": ("飲み放題付き宴会コースの通常料金は、お一人様税込3,500円から（金・土・祝前日は4,000円から）。鍋ありで黒豚しゃぶを選べるコースは4,500円から、生本まぐろ入りは5,000円から。2名様から。12/26〜1/3は各コースお一人様＋500円。献立、お席の時間、単品料理の価格をご案内。",
              "Party courses with free-flow drinks from ¥3,500 per person incl. tax (¥4,000 on Fri, Sat and holiday eves). Kurobuta shabu-shabu from ¥4,500 (hot-pot version), bluefin from ¥5,000. From two guests; +¥500 from 26 Dec to 3 Jan. Full menus, table times and à la carte prices."),
 "t_room": ("掘りごたつ個室・宴会のご相談｜炭炉庵 天文館店【公式】", "Private rooms & parties | Sumiroan Tenmonkan (official)"),
 "d_room": ("天文館の炭炉庵の個室・宴会案内。全席が掘りごたつの個室で、2名・4名・6名・8名用のお部屋があります。9名様以上の宴会は、全員同じ部屋で利用できるかと部屋割りを確認してご案内します。会社宴会・歓送迎会・接待のご相談はお電話で。",
            "Private rooms and parties at Sumiroan, Tenmonkan. Every seat is in a private room with sunken-floor seating, for 2, 4, 6 or 8 guests. For 9 or more, we check whether one room is possible and how rooms will be arranged. Please call."),
})

# 5回目の壁打ちを反映（黒豚しゃぶの料金FAQ）
FAQ[2] = (("黒豚しゃぶしゃぶは、いくらで食べられますか。", "How much is the kurobuta shabu-shabu?"),
  ("単品は2人前からのご注文で、1人前2,178円（税込）です。黒豚しゃぶを選べる鍋ありのコースは2名様からで、通常料金は料理のみお一人様3,500円（税込）から、飲み放題付き4,500円（税込）からです。12月26日〜1月3日は、コース料金にお一人様＋500円が加算されます。各コースの鍋の内容は、コース一覧をご確認ください。",
   "À la carte it is ¥2,178 per person (tax incl.), minimum two servings. Courses where you can choose kurobuta shabu-shabu (hot-pot version) start at ¥3,500 per person food-only or ¥4,500 with free-flow drinks, from two guests. +¥500 per person from 26 Dec to 3 Jan. See the course list for each hot pot."))


# ================================================================ 第3版（2026-12-03）高級感の作り直し
ALT.update({
 "hero": ("湯気の立つ二色鍋から箸で持ち上げた鹿児島県産黒豚のしゃぶしゃぶ", "Kagoshima kurobuta pork lifted from a steaming split hot pot"),
 "lift": ("二色鍋でしゃぶしゃぶにする鹿児島県産黒豚", "Kagoshima kurobuta shabu-shabu in a split pot"),
 "set": ("黒い大皿に花の形に盛った鹿児島県産黒豚と野菜、二色鍋", "Kagoshima kurobuta arranged like a flower, with vegetables and the split pot"),
 "niku": ("花の形に盛った鹿児島県産黒豚のしゃぶしゃぶ肉", "Kagoshima kurobuta slices arranged like a flower"),
 "tsukune": ("黒豚つくねの鉄板焼き", "Kurobuta meatballs on a hot stone"),
 "katsu": ("かごしま黒豚のミルフィーユ一口かつ", "Layered kurobuta cutlet bites"),
 "nankotsu": ("黒豚軟骨の味噌煮", "Miso-braised kurobuta cartilage"),
 "kaki": ("牡蠣のカンカン焼き", "Oysters steamed in a tin"),
})
T.update({
 "hero_k": ("鹿児島 天文館", "Tenmonkan, Kagoshima"),
 "hero_name": ("炭炉庵 天文館店", "Sumiroan"),
 "hero_h": ("鹿児島の、|いちばん|おいしいところだけ。", "Only the very best|of Kagoshima."),
 "hero_p": ("黒豚しゃぶしゃぶと、生本まぐろ。全席、掘りごたつの個室。天文館通電停のすぐそば。", "Kurobuta shabu-shabu and fresh bluefin tuna, in private rooms with sunken-floor seating, by Tenmonkan-dori tram stop."),
 "hero_price": ("飲み放題付きの宴会コース", "Party courses with free-flow drinks"), "hero_price_v": ("3,500", "¥3,500"),
 "hero_price_n": ("金・土・祝前日は4,000円より（税込・お一人様）", "¥4,000 on Fri, Sat & holiday eves (per person, tax incl.)"),
 "cta_call": ("ご予約", "Reserve"), "cta_course": ("お品書き", "Menu"),
 "scroll": ("Scroll", "Scroll"),
 "def_k": ("Sumiroan", "Sumiroan"), "def_h": ("しつらえは料亭、値段は居酒屋。", "A ryotei setting at izakaya prices."),
 "lad_k": ("Price", "Price"), "lad_h2": ("お値段のこと。", "About the price."),
 "lad_h": ("飲み放題付きの宴会コース", "Party courses with free-flow drinks"),
 "sig_k": ("Specialité", "Specialities"), "sig_h": ("炭炉庵の三品。", "Three dishes to know us by."),
 "s1_n": ("黒豚のしゃぶしゃぶ", "Kagoshima kurobuta shabu-shabu"),
 "s1_d": ("花のように盛った黒豚を、二色鍋で。出汁は六種から、二つお選びいただけます。", "Kurobuta arranged like a flower, cooked in a split pot. Choose two broths from six."),
 "s1_p": ("単品 一人前", "À la carte, per person"), "s1_pv": ("2,178", "¥2,178"), "s1_pn": ("円（税込・二人前より）", "(tax incl., min. two)"),
 "s2_n": ("生本まぐろ", "Fresh bluefin tuna"),
 "s2_d": ("冷凍していない、生の本まぐろ。希少部位のトロ刺し、生本まぐろと生まぐろを食べ比べるレアステーキ。", "Never-frozen bluefin. Rare-cut toro sashimi, and a seared rare steak comparing bluefin with fresh tuna."),
 "s2_p": ("トロ刺し", "Toro sashimi"), "s2_pv": ("1,848", "¥1,848"), "s2_pn": ("円（税込）", "(tax incl.)"),
 "s3_n": ("冬の土鍋ご飯", "Winter clay-pot rice"),
 "s3_d": ("ご注文をいただいてから、土鍋で炊き上げます。本まぐろ・いくら・うにの「贅沢三宝」をはじめ七種。炊き上がりまで約二十分。", "Cooked to order in a clay pot. Seven kinds, led by bluefin, salmon roe and sea urchin. About twenty minutes."),
 "s3_p": ("二人前より", "Min. two servings"), "s3_pv": ("1,428", "¥1,428"), "s3_pn": ("円〜2,748円（税込）", "to ¥2,748 (tax incl.)"),
 "dashi_h": ("選べる出汁　六種", "Six broths"),
 "win_k": ("Winter", "Winter"), "win_h": ("冬の一品。", "Winter dishes."),
 "course_k": ("Course", "Courses"), "course_h": ("宴会コース", "Party courses"),
 "course_p": ("すべて飲み放題付き、個室をご用意します。二名様より。各価格に「鍋なし」と「鍋あり」がございます。", "All include free-flow drinks and a private room, from two guests. Each price comes with or without hot pot."),
 "cta_menu": ("献立と条件を見る", "See full menus and conditions"),
 "room_k": ("Private room", "Private rooms"), "room_h": ("全席、掘りごたつの個室。", "Every seat is in a private room."),
 "cta_room": ("個室・宴会のご案内", "Rooms & parties"),
 "info_k": ("Access", "Access"), "info_h": ("天文館通電停の、すぐそば。", "By Tenmonkan-dori tram stop."),
 "faq_k": ("Q & A", "Q & A"), "faq_h": ("よくあるご質問", "Questions"),
 "rsv_k": ("Reservation", "Reservations"), "rsv_h": ("ご予約・ご相談", "Reservations"),
 "alc_k": ("À la carte", "À la carte"), "alc_h": ("単品のお品書き", "À la carte"),
 "clist_h": ("献立のちがい", "What each course includes"),
 "plan_h": ("飲み放題のみ・二次会", "Drinks only and after-parties"),
 "rt_h": ("個室の種類", "Room types"), "sc_h": ("ご利用の場面", "Occasions"), "flow_h": ("幹事さまへ", "For organisers"),
 "nav_reserve": ("ご予約", "Reserve"),
})
# 冬の一品（ホットペッパー料理ページの税込価格）
WINTER = [("tsukune", ("黒豚つくねの鉄板焼き", "Kurobuta meatballs"), "1,098"), ("katsu", ("黒豚のミルフィーユ一口かつ", "Layered kurobuta cutlet"), "1,428"),
          ("nankotsu", ("黒豚軟骨の味噌煮", "Miso-braised kurobuta cartilage"), "1,098"), ("kaki", ("牡蠣のカンカン焼き 殻付き4個", "Oysters steamed in a tin, four"), "2,198")]
# トップの品書き用の一言
SHINA = {3500: ("薩摩地鶏のたたき、枕崎産かつお、黒豚つくね", "Chicken tataki, Makurazaki bonito, kurobuta meatball"),
         4000: ("お造り二種、薩摩地鶏、土鍋ご飯 または 和牛もつ鍋", "Two kinds of sashimi, chicken, clay-pot rice or wagyu offal hot pot"),
         4500: ("生まぐろのお造り、ねぎとろ土鍋ご飯 または 黒豚しゃぶしゃぶ", "Fresh tuna sashimi, clay-pot rice or kurobuta shabu-shabu"),
         5000: ("生本まぐろ赤身、地鶏刺し、選べる土鍋ご飯 または 黒豚しゃぶしゃぶ", "Bluefin, chicken sashimi, clay-pot rice or kurobuta shabu-shabu"),
         6000: ("生本まぐろ赤身と中トロ、溶岩焼き、黒豚三種のしゃぶしゃぶ", "Bluefin lean and toro, lava-stone grill, three-cut kurobuta shabu-shabu"),
         9000: ("生本まぐろ大トロ、A5黒毛和牛、黒牛と黒豚のしゃぶしゃぶ", "Fatty toro, A5 wagyu, black beef and kurobuta shabu-shabu"),
         7000: ("牡蠣六皿と、牡蠣と黒豚の出汁しゃぶ。冬限定", "Six oyster dishes and oyster-kurobuta shabu-shabu. Winter only")}
T.update({"course_h1": ("お品書き", "Menu"), "occ_k": ("Occasion", "Occasions"), "flow_k": ("How to book", "How to book")})
T.update({"def_h": ("鹿児島の贅を、日常に。", "Kagoshima's finest, for an ordinary evening."),
 "def_p": ("炭炉庵（すみろあん）天文館店は、鹿児島市・天文館のフォリス観光ビル天文館 地下1階にある居酒屋です。名物は鹿児島県産黒豚のしゃぶしゃぶと生本まぐろ。全席が掘りごたつの個室で、ご友人とのお食事から会社のご宴会までお使いいただけます。飲み放題付きの宴会コースは二名様から、3,500円（税込・お一人様、金・土・祝前日は4,000円）より。市電「天文館通」電停のすぐそば、16時から24時まで、定休日はありません。",
           "Sumiroan Tenmonkan is an izakaya on the basement floor of Foris Kanko Bldg. Tenmonkan in Kagoshima City, known for Kagoshima kurobuta pork shabu-shabu and fresh bluefin tuna. Every seat is in a private room with sunken-floor seating, for dinners with friends and company parties alike. Party courses with free-flow drinks start at ¥3,500 per person including tax (¥4,000 on Fridays, Saturdays and the eve of holidays), from two guests. By Tenmonkan-dori tram stop; open 16:00 to 24:00 every day.")})
# 壁打ち2回目
T.update({
 "hero_k": ("天文館 ｜ 黒豚しゃぶしゃぶと生本まぐろ", "Tenmonkan ｜ Kurobuta shabu-shabu & fresh bluefin tuna"),
 "hero_p": ("全席 掘りごたつ個室", "All private rooms, sunken-floor seating"),
 "hero_p2": ("天文館通電停のすぐそば", "By Tenmonkan-dori tram stop"),
 "hero_price": ("飲み放題付き宴会コース", "Party courses with free-flow drinks"),
 "cta_call": ("電話で予約", "Call to reserve"), "cta_course": ("宴会コース", "Courses"),
 "sig_k": ("Signature", "Signature"),
 "lad_h2": ("宴のご予算", "Party budgets"), "lad_sub": ("鹿児島の美味を、飲み放題付きのコースで。", "Kagoshima's best, in courses with free-flow drinks."),
 "lad1": ("宴会コース", "Party courses"), "lad1_d": ("薩摩地鶏のたたき、枕崎産かつお、黒豚つくね", "Chicken tataki, Makurazaki bonito, kurobuta meatball"),
 "lad2": ("黒豚しゃぶを選べるコース", "With kurobuta shabu-shabu"), "lad2_d": ("生まぐろのお造りと、黒豚二種のしゃぶしゃぶ", "Fresh tuna sashimi and two-cut kurobuta shabu-shabu"), "lad2_n": ("鍋ありのコースで黒豚しゃぶを選んだ場合", "when chosen in the hot-pot version"),
 "lad3": ("生本まぐろ入りのコース", "With fresh bluefin"), "lad3_d": ("生本まぐろ赤身、薩摩地鶏刺し、選べる土鍋ご飯", "Bluefin, chicken sashimi, clay-pot rice of your choice"), "lad3_n": ("5,000円以上のコースのお造りに入ります", "in the sashimi of courses from ¥5,000"),
 "lad_note": ("すべて税込・お一人様の料金です。飲み放題付き、二名様より。12月26日〜1月3日は各コースお一人様＋500円です。", "Per person, tax incl., with free-flow drinks, from two guests. +¥500 per person from 26 Dec to 3 Jan."),
 "cta_menu": ("全七種の宴会コースを見る", "See all seven courses"),
})
# 壁打ち3回目の前に入れた誘導
T.update({
 "s1_l": ("黒豚しゃぶしゃぶを選べるコースを見る", "Courses with kurobuta shabu-shabu"),
 "s2_l": ("生本まぐろ入りのコースを見る", "Courses with bluefin"),
 "s3_l": ("土鍋ご飯の種類と価格を見る", "All clay-pot rice dishes"),
 "kan_k": ("For organisers", "For organisers"), "kan_h": ("ご宴会のご相談", "Planning a party"),
 "kan1_h": ("二名様から八名様", "2 to 8 guests"), "kan1_p": ("人数に合う掘りごたつの個室をご用意します。", "A private room to suit your group."),
 "kan2_h": ("九名様以上", "9 or more"), "kan2_p": ("全員同じ部屋でのご利用ができるか、部屋割りを確かめてご案内します。", "We check whether one room is possible and how rooms will be arranged."),
 "kan3_h": ("請求書払い", "Invoice"), "kan3_p": ("会社のご宴会は、請求書でのお支払いも承ります。", "Company parties can be paid by invoice."),
 "kan4_h": ("当日のご予約", "Same day"), "kan4_p": ("当日でも承ります。お電話でお席をご確認ください。", "Same-day bookings are welcome; please call."),
})
# 壁打ち3回目
ROOM_TOTAL = sum(int(c) for _, c, _ in ROOMS)
T.update({
 "t_top": ("炭炉庵（すみろあん）天文館店【公式】｜黒豚しゃぶしゃぶ・個室宴会の居酒屋", "Sumiroan Tenmonkan (official) | Kurobuta shabu-shabu & private-room izakaya in Kagoshima"),
 "d_top": ("鹿児島・天文館の個室居酒屋「炭炉庵（すみろあん）」。鹿児島県産黒豚のしゃぶしゃぶと生本まぐろが名物。全席掘りごたつ個室、飲み放題付き宴会コース3,500円より（金・土・祝前日は4,000円より）。天文館通電停すぐ。",
           "Sumiroan, a private-room izakaya in Tenmonkan, Kagoshima. Known for Kagoshima kurobuta shabu-shabu and fresh bluefin tuna. Party courses with free-flow drinks from ¥3,500 (¥4,000 on Fri, Sat and days before holidays). By Tenmonkan-dori tram stop."),
 "t_course": ("黒豚しゃぶしゃぶ・宴会コース｜炭炉庵 天文館店【公式】", "Kurobuta shabu-shabu & party courses | Sumiroan Tenmonkan (official)"),
 "t_room": ("天文館の個室宴会・掘りごたつ個室｜炭炉庵 天文館店【公式】", "Private rooms & parties in Tenmonkan | Sumiroan (official)"),
 "def_p1": ("炭炉庵（すみろあん）天文館店は、鹿児島・天文館のフォリス観光ビル天文館 地下1階にある個室居酒屋です。名物は、鹿児島県産黒豚のしゃぶしゃぶと生本まぐろ。",
            "Sumiroan Tenmonkan is a private-room izakaya on basement level 1 of the Foris Kanko Building in Tenmonkan, Kagoshima. It is known for Kagoshima kurobuta shabu-shabu and fresh bluefin tuna."),
 "def_p2": ("全席が掘りごたつの個室で、ご友人とのお食事から会社のご宴会までお使いいただけます。市電「天文館通」電停のすぐそばです。",
            "Every seat is in a private room with sunken-floor seating, for dinners with friends or company parties. It is right by the Tenmonkan-dori tram stop."),
 "s1_l": ("黒豚しゃぶしゃぶを選べるコース", "Courses with kurobuta shabu-shabu"), "s1_ln": ("4,500円より・鍋ありコース", "from ¥4,500, hot-pot version"),
 "s2_l": ("生本まぐろ入りの宴会コース", "Party courses with bluefin"), "s2_ln": ("5,000円より", "from ¥5,000"),
 "s3_l": ("土鍋ご飯のお品書き", "Clay-pot rice menu"), "s3_ln": ("冬限定・七種", "winter only, seven kinds"),
 "dashi_h": ("選べる出汁、六種。", "Six broths."), "dashi_sub": ("お好みの二種を、一つの鍋で。", "Choose two for one pot."),
 "room_sub": ("ご友人とのお食事から、会社のご宴会まで。", "From dinner with friends to company parties."),
 "room_total": ("掘りごたつの個室", "private rooms"), "room_unit": ("室", ""),
 "kan1_h": ("二名様から八名様", "2 to 8 guests"), "kan1_p": ("人数に合わせた個室をご用意します。", "A room to suit your group."),
 "kan2_h": ("九名様以上", "9 or more"), "kan2_p": ("全員同じ部屋にできるか、部屋割りを確かめてご案内します。", "We check whether one room is possible and how rooms will be arranged."),
 "kan3_h": ("会社のご宴会", "Company parties"), "kan3_p": ("請求書でのお支払いをご相談いただけます。", "Payment by invoice can be arranged."),
 "kan4_h": ("当日のご予約", "Same day"), "kan4_p": ("お席が空いていれば承ります。お電話でご確認ください。", "Welcome when a room is free; please call."),
 "cta_consult": ("電話で相談", "Call to ask"),
 "seasonal_k": ("Seasonal", "Seasonal"), "seasonal_h": ("季節限定のご宴会", "Seasonal party course"),
 "kaki_h": ("牡蠣づくしコース", "Winter oyster course"),
})
# 壁打ち4回目
GEO = (31.59033, 130.55368)   # Googleマップのピン位置（公開前にGBP管理画面で再確認）
UPDATED = ("2026年12月3日", "3 December 2026")
T.update({
 "lad_link": ("献立を見る", "See the menu"),
 "updated_l": ("コース・料理の最終更新日", "Courses and menu last updated"),
 "media_h": ("炭炉庵の掲載ページ（グルメサイト・SNS）", "Sumiroan on restaurant sites and social media"),
 "room_ph_k": ("鹿児島・天文館", "Tenmonkan, Kagoshima"),
 "room_ph_sub": ("二人で語らう夜も、仲間と囲む宴も。", "For two, or for the whole team."),
})

# 壁打ち5回目（最終）
T.update({"hero_price_n": ("金・土・祝前日は4,000円より／12月26日〜1月3日は＋500円（税込・お一人様）", "¥4,000 on Fri, Sat & holiday eves; +¥500 from 26 Dec to 3 Jan (per person, tax incl.)")})
SHOW_ROOM_TOTAL = True   # 店長確認で室数が違った場合は False にする（トップの「23室」が消える）

# ===== 2026-12-06 間取り・ネット予約・人気の裏付け（出どころはホットペッパーの掲載） =====
NET_URL = "https://www.hotpepper.jp/strJ003474520/yoyaku/"
REVIEW_SRC = ("ホットペッパーグルメ", "https://www.hotpepper.jp/strJ003474520/report/", "4.1", "147", ("2026年12月", "Dec 2026"))
MAX_GUESTS = 230
UPDATED = ("2026年12月6日", "6 December 2026")
ROOMS = [
 (("4名様", "4 guests"), "2", ("お二人から。ご家族、少人数の飲み会、接待", "From two guests: families, small gatherings")),
 (("6名様", "6 guests"), "14", ("職場の飲み会、女子会、誕生日", "Work gatherings, birthdays")),
 (("8名様", "8 guests"), "6", ("部署の飲み会、接待、顔合わせ", "Team gatherings, business dinners")),
]
ROOM_TOTAL = sum(int(c) for _, c, _ in ROOMS)
# 宴会の席の取り方。ホットペッパーに載せている席レイアウト図（パターン1〜7）と同じ卓の並び・同じ範囲。
# 区画: C1〜C7=中央の6名卓（1段に2卓）, R1〜R5=右の8名卓, R6・R7=右の4名卓, L6・L7=左の8名卓, S2=2名卓, S12=12名卓
FLOOR_PLANS = [
 (("20名様前後", "About 20"), {"C4", "C5"}, [("c", 4, 5)], ("6名卓を4つ、ひと続きに。部署の飲み会、少人数の歓送迎会に。", "Four six-seat tables joined. Team dinners and small send-offs.")),
 (("30名様前後", "About 30"), {"C1", "C2", "C3"}, [("c", 1, 3)], ("6名卓を6つ。課やチームの忘年会、同期会に。", "Six six-seat tables. Year-end parties for a team.")),
 (("40名様前後", "About 40"), {"R1", "R2", "R3", "R4", "R5"}, [("r", 1, 5)], ("8名卓を5つ並べた一列。会社の宴会、同窓会に。", "A row of five eight-seat tables. Company parties, reunions.")),
 (("50名様前後", "About 50"), {"C4", "C5", "C6", "C7"}, [("c", 4, 7)], ("6名卓を8つ。支店や事業部の宴会に。", "Eight six-seat tables. Branch or division parties.")),
 (("60名様前後", "About 60"), {"C6", "C7", "L6", "L7", "R4", "R5"}, [("lc", 6, 7), ("r", 4, 5)], ("6名卓4つと8名卓4つ。歓送迎会、懇親会に。", "Four six-seat and four eight-seat tables. Receptions and send-offs.")),
 (("100名様前後", "About 100"), {"C4", "C5", "C6", "C7", "R1", "R2", "R3", "R4", "R5"}, [("c", 4, 7), ("r", 1, 5)], ("6名卓8つと8名卓5つ。全社の忘年会、結婚式の二次会に。", "Eight six-seat and five eight-seat tables. Company-wide parties.")),
 (("貸切 最大230名様", "Whole venue, up to 230"), "ALL", [("all", 0, 0)], ("店内をまるごと貸切に。着席で最大230名様まで。", "The whole restaurant, seated, for up to 230 guests.")),
]
FAQ = [f for f in FAQ if "9名以上" not in f[0][0] and "個室はありますか" not in f[0][0] and "当日でも予約" not in f[0][0]]
FAQ[0:0] = [
 (("個室はありますか。", "Do you have private rooms?"),
  ("全席が、壁と扉で仕切った掘りごたつの個室です。4名様用が2室、6名様用が14室、8名様用が6室あります。お二人でもご利用いただけます。",
   "Yes. Every seat is in a private room with walls, a door and sunken-floor seating: two rooms for 4, fourteen for 6 and six for 8. Parties of two are welcome.")),
 (("20名、50名、100名の宴会はできますか。", "Can you seat 20, 50 or 100 guests together?"),
  ("できます。個室の仕切りを外して、20名様・30名様・40名様・50名様・60名様・100名様前後の一部屋にします。貸切は最大230名様です。席の取り方は「個室・宴会」のページの見取り図に載せています。",
   "Yes. We open the partitions to make one room for about 20, 30, 40, 50, 60 or 100 guests, and the whole venue seats up to 230. See the floor plans on the Private rooms page.")),
 (("ネットで予約できますか。当日でも予約できますか。", "Can we book online, or on the day?"),
  ("ネット予約はホットペッパーグルメの予約ページで24時間受け付けています。当日のご予約、10名様以上のご宴会、お席のご相談はお電話（099-248-9242）が確実です。",
   "Online booking is open 24 hours on Hot Pepper Gourmet. For same-day bookings, parties of 10 or more, or seating questions, please call 099-248-9242.")),
]
T.update({
 "cta_net": ("ネットで予約", "Book online"), "cta_call": ("電話で予約", "Call"), "cta_course_t": ("宴会コースを見る", "See the courses"),
 "net_note": ("24時間受付。ホットペッパーグルメの予約ページが開きます。", "Open 24 hours. Opens our booking page on Hot Pepper Gourmet."),
 "nav_reserve": ("ご予約", "Reserve"),
 "hero_p": ("全席 扉付きの掘りごたつ個室", "All private rooms, with doors and sunken-floor seating"),
 "room_h": ("全席、扉のある掘りごたつ個室。", "Every seat in a private room."),
 "room_sub": ("お二人の夜から、230名様の貸切まで。", "From dinner for two to the whole venue for 230."),
 "room_p": ("全席が、壁と扉で仕切った掘りごたつの個室です。4名様・6名様・8名様の個室が22室。仕切りを外せば、20名様から100名様前後の一部屋になり、貸切は最大230名様まで承ります。",
            "Every seat is in a private room with walls, a door and sunken-floor seating: 22 rooms for 4, 6 or 8. Open the partitions and they become one room for 20 to about 100 guests; the whole venue seats up to 230."),
 "rt_note": ("室数はホットペッパーグルメの掲載と同じです。お二人でのご利用は4名様用の個室にご案内します。", "Room counts match our Hot Pepper Gourmet listing. Parties of two are seated in a room for four."),
 "tier1_h": ("2〜8名様", "2 to 8 guests"), "tier1_p": ("4名様・6名様・8名様用の個室から、人数に合うお部屋をご用意します。", "A room for 4, 6 or 8, to suit your group."),
 "tier2_h": ("10名様以上", "10 or more"), "tier2_p": ("個室の仕切りを外して、人数に合わせた一部屋にします。下の見取り図をご覧ください。", "We open the partitions to make one room for your group. See the floor plans below."),
 "fl_k": ("Floor plan", "Floor plan"), "fl_h": ("店内の見取り図と、宴会の席の取り方", "Floor plan and party layouts"),
 "fl_p": ("個室の仕切りを外して、人数に合わせた一部屋にします。色の付いた卓と枠が、その人数で使う範囲です。", "We open the partitions to make one room for your group. Highlighted tables and the frame show the area used."),
 "fl_note": ("卓の並びは店内のとおりです。人数は着席のめやすで、前後の人数にも合わせます。ここにない人数も、お電話でご相談ください。", "Tables are drawn as they stand in the restaurant. Numbers are seated guides; we adjust for groups in between. Please call for other sizes."),
 "fl_link": ("店内の見取り図を見る", "See the floor plans"),
 "kan1_h": ("二名様から八名様", "2 to 8 guests"), "kan1_p": ("人数に合わせた個室をご用意します。", "A room to suit your group."),
 "kan2_h": ("二十名様から百名様", "20 to 100 guests"), "kan2_p": ("個室の仕切りを外して、全員が同じ一部屋に。貸切は最大230名様まで。", "Partitions open to seat everyone in one room. Whole venue up to 230."),
 "big_h": ("幹事さまへ", "For organisers"),
 "big_p": ("日にちとおおよその人数が分かれば、使える部屋をすぐにお答えします。人数が前後しても、見取り図の範囲を広げて合わせます。", "Tell us the date and a rough headcount and we will tell you which room is free. If numbers change, we widen the area."),
 "fact1": ("口コミ", "Reviews"), "fact1_u": ("件", ""), "fact2": ("掘りごたつ個室", "Private rooms"), "fact2_u": ("室", ""), "fact3": ("貸切", "Whole venue"), "fact3_u": ("名様まで", " guests"),
 "fact_src": ("口コミの件数と評価（5点中{r}）は{s}、{d}時点。", "Review count and rating ({r} of 5) from {s}, as of {d}."),
 "def_p2": ("全席が扉のある掘りごたつの個室で、お二人のお食事から230名様の貸切までお使いいただけます。市電「天文館通」電停のすぐそばです。",
            "Every seat is in a private room with a door and sunken-floor seating, for dinner for two up to the whole venue for 230. It is right by the Tenmonkan-dori tram stop."),
 "rsv_p": ("ネット予約は24時間。当日のご予約、10名様以上のご宴会、お席のご相談はお電話が確実です。", "Book online any time. For same-day bookings, parties of 10 or more, or seating questions, please call."),
 "d_top": ("鹿児島・天文館の個室居酒屋「炭炉庵（すみろあん）」。鹿児島県産黒豚のしゃぶしゃぶと生本まぐろが名物。全席が扉のある掘りごたつ個室、貸切は最大230名様。飲み放題付き宴会コース3,500円より（金・土・祝前日は4,000円より）。天文館通電停すぐ。",
           "Sumiroan, a private-room izakaya in Tenmonkan, Kagoshima. Known for Kagoshima kurobuta shabu-shabu and fresh bluefin tuna. Every seat in a private room; whole venue up to 230. Party courses with free-flow drinks from ¥3,500 (¥4,000 on Fri, Sat and days before holidays)."),
})
for c in COURSES:
    if c.get("pop"):
        c["name"] = ("一番人気", "Most booked")

T.update({"fact2": ("扉付き個室", "Private rooms"), "fact3": ("貸切 最大", "Whole venue"), "fact3_u": ("名", "")})
T.update({
 "i_seats_v": ("全席、扉のある掘りごたつ個室（4名・6名・8名、全22室）。仕切りを外して20〜100名様の一部屋、貸切は最大230名様。分煙", "All private rooms with doors and sunken-floor seating (22 rooms for 4, 6 or 8). Rooms open into one for 20 to 100; whole venue up to 230."),
 "d_room": ("天文館の炭炉庵の個室・宴会案内。全席が扉のある掘りごたつ個室（4名・6名・8名、全22室）。仕切りを外して20名〜100名様の一部屋に、貸切は最大230名様。店内の見取り図と席の取り方を掲載。",
            "Private rooms and parties at Sumiroan, Tenmonkan. 22 private rooms with doors and sunken-floor seating; rooms open into one for 20 to 100 guests, whole venue up to 230. Floor plans included."),
})
# 壁打ち6回目
T.update({
 "cta_net": ("空席確認・ネット予約", "Check availability & book"), "cta_net_s": ("ネット予約", "Book online"),
 "room_top_h": ("天文館に、二十二の個室。", "Twenty-two private rooms in Tenmonkan."),
 "room_sub": ("全席、壁と扉で仕切った掘りごたつ個室。お二人の夜から、230名様の貸切まで。", "Every seat behind walls and a door, with sunken-floor seating. From dinner for two to the whole venue for 230."),
 "room_ph_sub": ("お二人の夜から、230名様の貸切まで。", "From dinner for two to the whole venue for 230."),
 "s3_d": ("冬にだけ炊く、七つの土鍋ご飯。ご注文をいただいてから炊き上げます。本まぐろ・いくら・うにの「贅沢三宝」をはじめ七種。炊き上がりまで約二十分。",
          "Seven clay-pot rice dishes, cooked only in winter and only to order: from bluefin, salmon roe and sea urchin onwards. About twenty minutes."),
 "fact1": ("口コミ", "Reviews"), "fact1_s": ("評価 4.1／5", "Rated 4.1 of 5"), "fact2_s": ("全席 掘りごたつ", "Sunken-floor seating"), "fact3_s": ("着席のご宴会", "Seated parties"),
 "fact_src": ("口コミの件数と評価は{s}の掲載、{d}時点。", "Review count and rating from {s}, as of {d}."),
 "fl_h": ("店内の見取り図と、宴会のお席。", "Floor plan and party seating"),
 "fl_note": ("卓の並びは店内のとおりで、入口・厨房・通路は省いています。人数は着席のめやすで、前後の人数にも合わせます。ここにない人数も、お電話でご相談ください。",
             "Tables are drawn as they stand; entrance, kitchen and corridors are omitted. Numbers are seated guides and we adjust for sizes in between."),
 "lg_on": ("ご利用いただくお席", "Tables used"), "lg_off": ("そのほかのお席", "Other tables"), "lg_box": ("一部屋にする範囲", "Area opened into one room"), "lg_tap": ("図を押すと大きく表示します。", "Tap a plan to enlarge."),
})
T.update({"fl_h": ("見取り図と、宴会のお席。", "Floor plan and party seating")})
# 壁打ち7回目
T.update({
 "hero_price_n": ("金・土・祝前日は4,000円より<br>12月26日〜1月3日は＋500円<br>税込・お一人様", "¥4,000 on Fri, Sat & holiday eves<br>+¥500 from 26 Dec to 3 Jan<br>Per person, tax incl."),
 "fact3_s": ("店内まるごと", "The whole venue"),
 "rsv_p": ("お二人のお食事から、大人数のご宴会まで。", "From dinner for two to large parties."),
 "rsv_tel_note": ("当日のご予約・10名様以上のご宴会は、お電話でのご相談がおすすめです。", "For same-day bookings and parties of 10 or more, we recommend calling."),
 "kashi_k": ("Private booking", "Private booking"), "kashi_h": ("店内貸切", "Whole venue"), "kashi_u": ("名様まで", " guests"), "kashi_max": ("最大", "Up to "),
 "kashi_p": ("店内をまるごと貸切に。大規模なご宴会は、お電話でご相談ください。", "The whole restaurant for your party. Please call to plan a large event."),
})
FLOOR_PLANS[-1] = (FLOOR_PLANS[-1][0], "ALL", FLOOR_PLANS[-1][2], ("店内をまるごと貸切に。最大230名様まで。", "The whole restaurant, for up to 230 guests."))
FAQ = [((q), (a[0].replace("お電話（099-248-9242）が確実です", "お電話（099-248-9242）でのご相談がおすすめです"), a[1])) for q, a in FAQ]

# ===== 2026-12-06 鹿児島県産へのこだわり（どれも献立にある名前だけ） =====
SANCHI = [
 (("鹿児島県産", "Kagoshima"), ("黒豚", "Kurobuta pork"), ("しゃぶしゃぶ、つくねの鉄板焼き、ミルフィーユかつ、土鍋ご飯", "Shabu-shabu, meatball, cutlet, clay-pot rice")),
 (("薩摩", "Satsuma"), ("地鶏", "Jidori chicken"), ("たたき、刺し、もも肉の溶岩焼き", "Tataki, sashimi, lava-stone grill")),
 (("枕崎", "Makurazaki"), ("かつお", "Bonito"), ("たたき", "Tataki")),
 (("鹿児島", "Kagoshima"), ("黒牛・黒毛和牛", "Wagyu beef"), ("黒豚と食べ比べるしゃぶしゃぶ、溶岩焼き", "Shabu-shabu with kurobuta, lava-stone grill")),
 (("知覧", "Chiran"), ("茶", "Tea"), ("抹茶とほうじ茶のアイス", "Matcha and hojicha ice cream")),
]
T.update({
 "san_k": ("From Kagoshima", "From Kagoshima"), "san_h": ("鹿児島県産に、こだわる。", "Kagoshima, on every table."),
 "san_p": ("黒豚、地鶏、かつお、黒牛、茶。鹿児島で育ったものを、鹿児島の真ん中で。", "Pork, chicken, bonito, beef and tea raised in Kagoshima, served in the heart of the city."),
 "def_p1": ("炭炉庵（すみろあん）天文館店は、鹿児島・天文館のフォリス観光ビル天文館 地下1階にある、鹿児島県産にこだわる個室居酒屋です。名物は、鹿児島県産黒豚のしゃぶしゃぶと生本まぐろ。",
            "Sumiroan Tenmonkan is a private-room izakaya on basement level 1 of the Foris Kanko Building in Tenmonkan, Kagoshima, built around produce from Kagoshima. It is known for Kagoshima kurobuta shabu-shabu and fresh bluefin tuna."),
 "d_top": ("鹿児島・天文館の個室居酒屋「炭炉庵（すみろあん）」。鹿児島県産黒豚のしゃぶしゃぶと生本まぐろが名物。薩摩地鶏、枕崎産かつおなど鹿児島県産にこだわる。全席が扉のある掘りごたつ個室、貸切は最大230名様。飲み放題付き宴会コース3,500円より。天文館通電停すぐ。",
           "Sumiroan, a private-room izakaya in Tenmonkan, Kagoshima, built around local produce: Kagoshima kurobuta shabu-shabu, Satsuma chicken, Makurazaki bonito, and fresh bluefin tuna. Every seat in a private room; whole venue up to 230. Party courses with free-flow drinks from ¥3,500."),
})
FAQ.insert(3, (("鹿児島県産の食材は、何が食べられますか。", "Which Kagoshima ingredients do you serve?"),
  ("鹿児島県産黒豚（しゃぶしゃぶ、つくねの鉄板焼き、ミルフィーユかつ）、薩摩地鶏（たたき、刺し、溶岩焼き）、枕崎産かつおのたたき、鹿児島黒牛と黒豚の食べ比べしゃぶしゃぶ、鹿児島県産黒毛和牛の溶岩焼き、知覧茶のアイスなどをご用意しています。",
   "Kagoshima kurobuta pork (shabu-shabu, meatball, cutlet), Satsuma jidori chicken (tataki, sashimi, lava-stone grill), Makurazaki bonito tataki, Kagoshima beef, and Chiran tea ice cream.")))
T.update({"fact2_s": ("掘りごたつ", "Sunken-floor seating")})

# ===== 2026-12-06 予約台帳（レストランボード）の実績。人数の集計だけを使う。お客様の情報は使わない =====
# ご来店数：2025年12月〜2026年11月の合計 14,276名（予約＋直接来店）。年に一度見直す
# 一番人気：2026年9月〜12月、どの月も4,500円コースの予約人数が最多（9月225名・10月214名・11月228名・12月342名）
# 12月は60名を超える宴会の予約あり（63名）。12月31日・1月1日は休み
VISITS = ("14,000", ("2025年12月〜2026年11月", "Dec 2025 – Nov 2026"))
T.update({
 "fact0": ("この一年のご来店", "Guests this past year"), "fact0_u": ("名様超", "+"), "fact0_s": ("ご予約と当日のご来店", "Bookings and walk-ins"),
 "fact_src": ("ご来店数は{p}の当店の予約台帳による集計。口コミの件数と評価は{s}の掲載、{d}時点。", "Guest count from our own booking records, {p}. Review count and rating from {s}, as of {d}."),
 "pop_note": ("「一番人気」は、2026年9月〜12月のご予約人数による当店の集計です。", "“Most booked” is based on our own booking numbers, Sep–Dec 2026."),
 "big_p": ("日にちとおおよその人数が分かれば、使える部屋をすぐにお答えします。六十名様を超えるご宴会も、ご予約をいただいています。人数が前後しても、見取り図の範囲を広げて合わせます。",
           "Tell us the date and a rough headcount and we will tell you which room is free. We regularly host parties of more than sixty. If numbers change, we widen the area."),
 "i_closed_v": ("12月31日・1月1日（ほかは無休）", "31 Dec and 1 Jan (open every other day)"),
 "rsv_hours": ("16:00 – 24:00　12月31日・1月1日は休業", "16:00 – 24:00   Closed 31 Dec & 1 Jan"),
})

# ===== 2026-12-06 夜2：社長の指示（場面の見やすさ・茶だし・Google口コミ・出典を書かない・単品は税抜（税込）・分煙） =====
REVIEW_SRC = ("Google", "", "4.4", "478", ("2026年12月", "Dec 2026"))
SANCHI[-1] = (("鹿児島", "Kagoshima"), ("茶", "Green tea"), ("しゃぶしゃぶの出汁「かごしま茶だし」", "“Kagoshima green tea broth” for shabu-shabu"))
T.update({
 "fact1": ("Googleの口コミ", "Google reviews"), "fact1_u": ("／5", " / 5"), "fact1_s": ("478件・2026年12月", "478 reviews, Dec 2026"),
 "s1_pn": ("・二人前より", " (tax incl., min. two)"), "s2_pn": ("", " (tax incl.)"), "s3_pn": ("", " to ¥2,748 (tax incl.)"),
 "alc_note": ("単品の価格は税抜で、（　）内が税込です。コースと飲み放題の価格は税込です。掲載は一部で、内容と価格は変わることがあります。", "All prices include tax. This is part of the menu; dishes and prices may change."),
 "kan3_h": ("分煙", "Smoking"), "kan3_p": ("分煙を徹底しています。たばこの煙が気にならないので、吸わない方も安心。吸われる方も、お席でお楽しみいただけます。", "Smoking and non-smoking are kept strictly apart, so non-smokers are comfortable and smokers are welcome too."),
 "kan4_h": ("会社のご宴会・当日のご予約", "Company parties, same day"), "kan4_p": ("請求書でのお支払いをご相談いただけます。当日も、お席が空いていれば承ります。", "Payment by invoice can be arranged. Same-day bookings are welcome when a room is free."),
 "sc5_h": ("海外からのお客様", "Guests from overseas"), "sc5_p": ("英語のご案内ページがあります。お支払いは銀聯・Alipay・WeChat Payにも対応しています。", "We have an English guide, and accept UnionPay, Alipay and WeChat Pay."),
 "sc6_h": ("たばこを吸う方・吸わない方", "Smokers and non-smokers"), "sc6_p": ("分煙を徹底しています。煙が気にならないので、どなたにも安心してお過ごしいただけます。", "Smoking areas are kept strictly apart, so everyone can relax."),
 "i_seats_v": ("全席、扉のある掘りごたつ個室（4名・6名・8名、全22室）。仕切りを外して20〜100名様の一部屋、貸切は最大230名様。分煙を徹底", "All private rooms with doors and sunken-floor seating (22 rooms for 4, 6 or 8). Rooms open into one for 20 to 100; whole venue up to 230. Strictly separated smoking."),
})
def _fix(a):
    return (a[0].replace("知覧茶のアイスなど", "しゃぶしゃぶの出汁「かごしま茶だし」など").replace("1人前2,178円（税込）", "1人前1,980円（税込2,178円）"), a[1].replace("and Chiran tea ice cream", "and a Kagoshima green tea broth for shabu-shabu"))
FAQ = [(q, _fix(a)) for q, a in FAQ]
FAQ.append((("たばこは吸えますか。煙は気になりませんか。", "Can we smoke? Will smoke bother us?"),
  ("分煙を徹底しています。全席が壁と扉で仕切った個室なので、たばこの煙が気になりません。吸わない方も安心してお過ごしいただけ、吸われる方もお楽しみいただけます。",
   "Smoking and non-smoking are kept strictly apart, and every seat is in a room with walls and a door, so smoke does not travel. Non-smokers are comfortable and smokers are welcome.")))
T.update({"kan4_h": ("法人・当日のご予約", "Company parties, same day")})
# 枕崎の行を強く（どれも献立にある品）
SANCHI[0] = (("鹿児島県産", "Kagoshima"), ("黒豚", "Kurobuta pork"), ("しゃぶしゃぶ、角煮、つくねの鉄板焼き、ミルフィーユかつ、土鍋ご飯", "Shabu-shabu, braised belly, meatball, cutlet, clay-pot rice"))
SANCHI[2] = (("枕崎", "Makurazaki"), ("かつお・きびなご", "Bonito & silver-stripe herring"), ("炭火で炙るかつおのたたき、枕崎直送 きびなごのお造り、出汁「かつお香る和風だし」", "Charcoal-seared bonito tataki, kibinago sashimi straight from Makurazaki, and a bonito dashi for shabu-shabu"))
T.update({"san_p": ("黒豚、地鶏、かつお、きびなご、黒牛、茶。鹿児島で育ったものを、鹿児島の真ん中で。", "Pork, chicken, bonito, beef and tea raised in Kagoshima, served in the heart of the city.")})
# 壁打ち8回目：鹿児島県産の段を三品の後ろへ、食材名を主役に
SANCHI[1] = (("薩摩", "Satsuma"), ("地鶏", "Jidori chicken"), ("たたき、お造り、もも肉の溶岩焼き", "Tataki, sashimi, lava-stone grill"))
SANCHI[2] = (("枕崎", "Makurazaki"), ("かつお・きびなご", "Bonito & kibinago"), ("炭火で炙る、枕崎のかつお。枕崎直送、きびなごのお造り。しゃぶしゃぶには、かつお香る和風だし。", "Charcoal-seared Makurazaki bonito; kibinago sashimi straight from the port; a bonito dashi for shabu-shabu."))
SANCHI[3] = (("鹿児島", "Kagoshima"), ("黒牛・黒毛和牛", "Wagyu beef"), ("黒豚と食べ比べるしゃぶしゃぶ、溶岩焼き", "Shabu-shabu alongside kurobuta, lava-stone grill"))
SANCHI[4] = (("鹿児島", "Kagoshima"), ("茶", "Green tea"), ("黒豚しゃぶしゃぶの、かごしま茶だし", "A Kagoshima green tea broth for kurobuta shabu-shabu"))
T.update({
 "san_p": ("山の幸、海の幸、薩摩の味。鹿児島で育ったものを、鹿児島の真ん中で。", "From the hills and the sea of Satsuma, served in the heart of Kagoshima."),
 "kan3_p": ("たばこの煙が気にならないよう、分煙を徹底しています。吸わない方も安心。吸われる方も、お楽しみいただけます。", "We keep smoking strictly separated so smoke does not bother anyone. Non-smokers can relax and smokers are welcome too."),
 "sc6_p": ("たばこの煙が気にならないよう、分煙を徹底しています。吸う方も、吸わない方も、安心してお過ごしいただけます。喫煙・禁煙のご希望は、ご予約の際にお知らせください。", "We keep smoking strictly separated. Tell us your preference when you book."),
 "fact0_s": ("直近12か月", "Past 12 months"), "fact1": ("Googleクチコミ", "Google reviews"),
 "alc_top": ("単品は税抜価格で、（　）内が税込価格です。", "All prices include tax."),
 "lad_note": ("すべて税込・お一人様の料金です。飲み放題付き、二名様より。12月26日〜1月3日は各コースお一人様＋500円です。12月31日・1月1日は休業いたします。", "Per person, tax incl., with free-flow drinks, from two guests. +¥500 per person from 26 Dec to 3 Jan. Closed 31 Dec and 1 Jan."),
})
FAQ = [(q, (a[0].replace("分煙を徹底しています。全席が壁と扉で仕切った個室なので、たばこの煙が気になりません。吸わない方も安心してお過ごしいただけ、吸われる方もお楽しみいただけます。", "たばこの煙が気にならないよう、分煙を徹底しています。全席が壁と扉で仕切った個室です。吸わない方も安心してお過ごしいただけ、吸われる方もお楽しみいただけます。喫煙・禁煙のご希望は、ご予約の際にお知らせください。"), a[1])) for q, a in FAQ]
T.update({"i_smoke_v": ("分煙を徹底しています。喫煙・禁煙のご希望は、ご予約の際にお知らせください。", "Smoking is strictly separated. Tell us your preference when you book.")})

# ===== 2026-12-06 写真の追加（統一メニューの撮影分）とブログ =====
ALT.update({
 "katsuo": ("炭火で炙った枕崎のかつおのたたき", "Charcoal-seared Makurazaki bonito tataki"),
 "kibinago": ("枕崎直送 きびなごのお造り", "Kibinago sashimi from Makurazaki"),
 "torisashi": ("薩摩地鶏のたたき", "Satsuma jidori chicken tataki"),
 "satsumaage": ("さつま揚げの盛り合わせ", "Assorted satsuma-age fish cakes"),
 "kakuni": ("黒豚の角煮", "Braised kurobuta pork belly"),
 "warayaki": ("鹿児島県産黒毛和牛の溶岩焼き", "Kagoshima wagyu grilled on lava stone"),
 "gokai": ("地鶏の豪快焼き", "Charcoal-grilled jidori chicken"),
})
# 鹿児島県産の段：写真つきの六品（産地・食材・料理・写真）
SANCHI_PH = [
 ("niku", ("鹿児島県産", "Kagoshima"), ("黒豚", "Kurobuta pork"), ("しゃぶしゃぶ、角煮、つくね、ミルフィーユかつ", "Shabu-shabu, braised belly, meatball, cutlet")),
 ("torisashi", ("薩摩", "Satsuma"), ("地鶏", "Jidori chicken"), ("たたき、お造り、もも肉の溶岩焼き", "Tataki, sashimi, lava-stone grill")),
 ("katsuo", ("枕崎", "Makurazaki"), ("かつお", "Bonito"), ("炭火で炙る、枕崎のかつお", "Seared over charcoal")),
 ("kibinago", ("枕崎直送", "From Makurazaki"), ("きびなご", "Kibinago"), ("銀色に光る、お造り", "Silver-striped sashimi")),
 ("warayaki", ("鹿児島県産", "Kagoshima"), ("黒毛和牛", "Wagyu beef"), ("溶岩焼き。黒豚と食べ比べるしゃぶしゃぶ", "Lava-stone grill; shabu-shabu with kurobuta")),
 ("satsumaage", ("薩摩", "Satsuma"), ("さつま揚げ", "Satsuma-age"), ("盛り合わせ", "Assorted")),
]
T.update({
 "san_tea": ("出汁にも、鹿児島。黒豚しゃぶしゃぶには「かごしま茶だし」と「かつお香る和風だし」をご用意しています。", "Kagoshima in the broth, too: a Kagoshima green tea broth and a bonito dashi for kurobuta shabu-shabu."),
 "kago_k": ("Kagoshima", "Kagoshima"), "kago_h": ("鹿児島の一品", "Kagoshima dishes"),
 "nav_blog": ("炭炉庵だより", "Journal"), "blog_more": ("記事を読む", "Read"), "blog_all": ("炭炉庵だよりを見る", "All posts"),
 "blog_ans": ("先に、答えを。", "In short"),
})
KAGO_STRIP = [("katsuo", ("炭火 カツオのたたき", "Bonito tataki"), "1,078"), ("torisashi", ("薩摩地鶏刺し", "Jidori chicken sashimi"), "1,078"),
              ("kakuni", ("黒豚の角煮", "Braised kurobuta belly"), "1,078"), ("gokai", ("地鶏の豪快焼き", "Grilled jidori chicken"), "1,628")]

# 個室の写真（ホットペッパーグルメ掲載の自店写真。加工なし、縮小のみ）
ALT.update({
 "room6": ("掘りごたつの個室。黒い卓に取り皿が並び、行灯の明かりが灯る", "Sunken-seat private room with a long black table and paper lanterns"),
 "room8": ("八名様の個室。木の卓に灯りと花をあしらった席", "Private room for eight with a wooden table and small lights"),
 "room6b": ("六名様の個室。行灯に照らされた掘りごたつの席", "Private room for six, lit by paper lanterns"),
 "room4": ("四名様の個室。間接照明の掘りごたつ席", "Private room for four with soft indirect lighting"),
})
ROOM_PH = [("room6", ("掘りごたつの個室", "Sunken-seat private room")), ("room8", ("八名様の個室", "Room for eight")),
           ("room6b", ("六名様の個室", "Room for six")), ("room4", ("四名様の個室", "Room for four"))]

# 最初の画面で切り替わる写真（1枚目は hero）
HERO_SLIDES = ["buta", "toro", "room6"]

# キャンセル規定（ホットペッパー掲載の文言どおり、2026-12-11 確認）
CANCEL_RULES = [
    ("コースのご予約：ご来店の10日前の0時から、コース料金の100%（お一人様あたり）がかかります。",
     "Course bookings: from 00:00 ten days before your visit, 100% of the course price per person."),
    ("席のみのご予約：ご来店当日の0時から、お一人様4,000円がかかります。",
     "Table-only bookings: from 00:00 on the day of your visit, ¥4,000 per person."),
    ("貸切：20日前まではコース料金の60%、10日前からはコース料金の100%。",
     "Private hire: 60% of the course price up to 20 days before, 100% from 10 days before."),
    ("10名様以上：7日前まではコース料金の50%、当日はコース料金の100%。",
     "10 or more guests: 50% of the course price up to 7 days before, 100% on the day."),
    ("それ以外：前日まではコース料金の50%、当日はコース料金の100%。",
     "Other bookings: 50% of the course price up to the day before, 100% on the day."),
    ("席のみのご予約は、お一人様4,000円として計算します。キャンセル料は、ご予約の時間を基準に計算します。",
     "Table-only bookings are calculated at ¥4,000 per person. Fees are counted from your booking time."),
]
