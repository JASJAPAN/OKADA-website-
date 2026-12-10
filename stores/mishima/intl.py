# -*- coding: utf-8 -*-
"""外国語ページ（韓国語・英語・繁体字・簡体字）の文言。価格と事実は content.py（日本語版）と同じものだけを書く。"""
P = {"katsuo": 1078, "tori": 1078, "kakuni": 1078, "shabu": 2178, "aged": 3960, "satsuma": 1078, "niku": 1408, "sashimi": 1958, "shirokuma": 968,
     "kibinago": 1078, "motsu": 1848, "kamameshi": 1319, "udon": 968, "nanban": 1188, "basashi": 1408}
COURSE_PRICES = [3500, 4000, 4500, 5000, 6000, 8000, 10000]

L = {}
L["ko"] = dict(
 code="ko", path="ko/", label="한국어", og="ko_KR", store="미시마 치쿠산", store_sub="三島畜産 · 가고시마 중앙역점",
 title="가고시마 중앙역 도보 3분 개인실 이자카야 | 미시마 치쿠산(三島畜産) 흑돼지 샤브샤브·향토요리",
 desc="JR 가고시마 중앙역에서 도보 약 3분. 전 좌석 개인실(호리고타쓰)에서 짚불구이 가다랑어, 사쓰마 토종닭, 흑돼지 샤브샤브 등 가고시마 향토요리를 드실 수 있는 이자카야입니다. 개인실 확약. 16:00~24:00(12월 31일·1월 1일 휴무). 메뉴와 가격·방문 방법 안내.",
 h1="가고시마 중앙역 개인실 이자카야", copy="사랑하는 가고시마의, 그 땅의 맛을.", sub="가고시마 중앙역 도보 3분 · 전 좌석 개인실",
 summary="미시마 치쿠산(三島畜産)은 JR 가고시마 중앙역에서 걸어서 약 3분 거리에 있는 개인실 이자카야입니다. 볏짚 불로 겉만 구운 가쓰오 타타키(가다랑어), 사쓰마 토종닭 사시미, 흑돼지 샤브샤브와 가쿠니, 솥밥 등 가고시마의 향토요리를 냅니다. 150석 모두 바닥이 파인 좌식(호리고타쓰) 개인실이며 2명부터 이용할 수 있습니다. 모든 좌석이 개인실이라 예약하시면 반드시 개인실로 안내해 드립니다. 영업시간은 16:00~24:00이며, 12월 31일과 1월 1일은 휴무입니다.",
 nav=["대표 메뉴", "코스", "방문 방법", "매장 정보", "자주 묻는 질문"], tel_label="전화 (일본어)", tax="가격은 모두 세금 포함입니다.",
 h_dishes="대표 메뉴와 가격", dishes=[
  ("katsuo", "짚불 가쓰오 타타키 (가다랑어)", "藁焼きカツオのたたき", "마쿠라자키산 가다랑어를 볏짚 불로 겉만 빠르게 구워 썰어 냅니다. 속은 날것입니다.", "katsuo"),
  ("torisashi", "사쓰마 토종닭 사시미 (날것)", "薩摩地鶏刺し", "가고시마에서는 닭고기를 사시미와 타타키로 먹습니다. 날것 또는 겉만 익힌 요리이며, 달콤한 규슈 간장과 생강을 곁들입니다.", "tori"),
  ("kakuni", "흑돼지 가쿠니 (간장 조림)", "黒豚の角煮", "가고시마 흑돼지를 오래 조린 요리입니다. 완전히 익힌 메뉴입니다.", "kakuni"),
  ("warayaki", "30일 숙성 국산 소고기 짚불구이 (살코기·등심 비교)", "30日熟成国産牛 赤身とロースの藁焼き食べ比べ", "30일 숙성한 일본산 소고기의 살코기와 등심을 짚불로 구워 함께 냅니다.", "aged"),
  ("satsumaage", "사쓰마아게 모둠 (일본식 어묵 튀김)", "さつま揚げの盛り合わせ", "생선 살을 반죽해 튀긴 가고시마의 명물입니다.", "satsuma"),
  ("shirokuma", "시로쿠마 (가고시마식 빙수)", "しろくま", "연유를 뿌린 얼음에 과일과 팥을 올린 가고시마의 빙수입니다.", "shirokuma")],
 h_more="그 밖의 메뉴", more=[("흑돼지 샤브샤브 (1인분, 2인분부터 주문)", "shabu"), ("와규 곱창전골 (1인분, 2인분부터 주문)", "motsu"), ("흑모 와규 스시 3점", "niku"), ("생선회 3종 모둠", "sashimi"),
  ("기비나고(샛줄멸) 사시미", "kibinago"), ("치킨난반 (타르타르 소스)", "nanban"), ("말고기 사시미 (살코기, 구마모토 직송)", "basashi"), ("솥밥 (고구마와 닭고기 소보로) ~", "kamameshi"), ("사쓰마 우동", "udon")],
 more_note="단품 메뉴는 약 80가지입니다. 한국어 메뉴는 없습니다. 매장에는 영어가 병기된 메뉴가 있습니다.",
 h_course="코스 (2시간 30분 음료 무제한 포함)", course_intro="1인 가격(세금 포함)이며 2명부터 예약할 수 있습니다. 가격마다 전골이 없는 구성과 있는 구성 중에서 고를 수 있습니다.",
 courses=["후유요이 코스 · 10품 (일~목요일·공휴일 한정)", "후유카제 코스 · 11품", "후유우타게 코스 · 12품", "미노리 코스 · 12품 (흑모 와규 구이 포함)", "이로도리 코스 · 13품 (말고기 사시미, 흑모 와규 구이 포함)", "가오리 코스 · 14품 (1인분씩 따로 담아 제공)", "기와미 코스 · 15품 (1인분씩 따로 담아 제공)"],
 course_notes=["금·토요일과 공휴일 전날은 2시간제입니다.", "음료 무제한 없이 요리만 주문하면 코스 요금에서 1,000엔이 빠집니다.", "12월 26일~1월 3일에는 코스 요금이 1인당 500엔 추가됩니다.", "음료 무제한에는 생맥주(더 프리미엄 몰츠), 하이볼, 사와, 가고시마 소주, 무알코올 음료가 포함됩니다."],
 h_visit="예약과 방문 방법", visit=[("예약 없이 방문", "예약 없이 방문하셔도 됩니다. 단, 만석일 경우 입장이 어려울 수 있습니다."),
  ("전화 예약", "예약은 전화로만 가능합니다. 전화 응대는 일본어로 진행됩니다. 묵고 계신 호텔 프런트에 전화를 부탁해 보시는 방법도 있습니다."),
  ("주문", "코스는 예약이 필요합니다. 예약 없이 오신 경우에는 단품으로 주문하시면 됩니다.")],
 h_card="직원에게 보여 주세요", card_intro="아래 일본어 문장을 직원에게 보여 주시면 됩니다.",
 h_raw="날것 요리 안내", raw="닭 사시미, 가다랑어 타타키, 말고기 사시미, 생선회는 날것 또는 겉만 익힌 요리입니다. 익힌 요리만 원하시면 직원에게 말씀해 주세요. 가쿠니, 사쓰마아게, 치킨난반, 샤브샤브, 솥밥은 익힌 요리입니다.",
 h_info="매장 정보", info=[("영업시간", "16:00~24:00 (주문 마감: 요리 23:00, 음료 23:30)"), ("휴무", "12월 31일, 1월 1일 휴무. 그 외에는 매일 영업합니다."),
  ("주소", "鹿児島県鹿児島市中央町7-1 地下1階 (가고시마시 주오초 7-1, 지하 1층)"), ("찾아오시는 길", "JR 가고시마 중앙역에서 도보 약 3분. 노면전차 다카미바시 정류장에서 도보 약 3분."),
  ("좌석", "150석, 전 좌석 개인실(개별 룸). 호리고타쓰(바닥 일부가 낮게 파여 있어 다리를 편하게 내릴 수 있는 좌식 테이블)입니다. 2명부터."), ("결제", "현금, 신용카드(VISA, Mastercard, JCB, AMEX, Diners, Discover, UnionPay), Alipay, WeChat Pay, PayPay, 교통계 IC카드"),
  ("흡연", "분연 (칸막이 있음, 흡연 전용실 없음)"), ("어린이", "어린이 동반 가능"), ("주차", "전용 주차장 없음 (주변 코인 주차장 이용)")],
 h_faq="자주 묻는 질문", faq=[
  ("가고시마 중앙역에서 걸어갈 수 있나요?", "네. JR 가고시마 중앙역에서 도보 약 3분입니다. 매장은 건물 지하 1층에 있습니다."),
  ("예약 없이 가도 되나요?", "예약 없이 방문하셔도 됩니다. 단, 만석일 경우 입장이 어려울 수 있습니다. 예약은 전화(일본어)로만 가능합니다."),
  ("혼자서도 갈 수 있나요? 개인실은 몇 명부터인가요?", "개인실은 2명부터 이용할 수 있습니다. 2명, 4명, 6명, 8명, 10명용 방이 있습니다."),
  ("흑돼지 샤브샤브는 얼마인가요?", "단품은 1인분 2,178엔(세금 포함)이며 2인분부터 주문할 수 있습니다. 4,500엔·5,000엔·6,000엔 코스의 전골 포함 구성에서도 고를 수 있습니다."),
  ("한국어 메뉴가 있나요?", "한국어 메뉴판은 없습니다. 영어가 함께 적힌 메뉴판이 있으며, 이 페이지에 대표 메뉴와 가격을 한국어로 적어 두었습니다."),
  ("카드나 간편결제를 쓸 수 있나요?", "신용카드, Alipay, WeChat Pay, PayPay, 교통계 IC카드를 사용할 수 있습니다."),
  ("닭 사시미는 날것인가요?", "네. 사시미는 날것이고 타타키는 겉만 익힌 요리입니다. 익힌 요리만 원하시면 가쿠니, 사쓰마아게, 치킨난반, 샤브샤브를 추천합니다."),
  ("몇 시까지 영업하나요?", "16:00부터 24:00까지입니다(12월 31일, 1월 1일 휴무). 요리 주문은 23:00, 음료 주문은 23:30까지입니다.")],
 map="Google 지도에서 열기", ja_site="일본어 사이트 (전체 메뉴)")

L["en"] = dict(
 code="en", path="en/", label="English", og="en_US", store="Mishima Chikusan", store_sub="三島畜産 · Kagoshima-Chuo Station",
 title="Mishima Chikusan | Private-room izakaya 3 min from Kagoshima-Chuo Station · Kagoshima local cuisine",
 desc="Private-room izakaya 3 min from JR Kagoshima-Chuo Station. Every booking gets a private room. Satsuma chicken sashimi, Kurobuta shabu-shabu. 16:00–24:00.",
 h1="Private-room izakaya at Kagoshima-Chuo Station", copy="Kagoshima's own food, served with love.", sub="3 minutes from Kagoshima-Chuo Station · every table in a private room",
 summary="Mishima Chikusan (三島畜産) is a private-room izakaya about three minutes on foot from JR Kagoshima-Chuo Station. It serves Kagoshima local cuisine: bonito seared over burning rice straw, Satsuma chicken sashimi, Kurobuta black pork as shabu-shabu and braised kakuni, and rice cooked to order in a pot. All 150 seats are in private rooms with sunken (horigotatsu) seating, for two guests or more. Because every seat is in a private room, every reservation is seated in a private room. Open 16:00 to 24:00; closed December 31 and January 1.",
 nav=["Signature dishes", "Courses", "How to visit", "Hours & access", "FAQ"], tel_label="Phone (Japanese)", tax="All prices include tax.",
 h_dishes="Signature dishes and prices", dishes=[
  ("katsuo", "Straw-seared bonito tataki", "藁焼きカツオのたたき", "Bonito from Makurazaki, seared quickly over a rice-straw fire and sliced. The centre is raw.", "katsuo"),
  ("torisashi", "Satsuma chicken sashimi", "薩摩地鶏刺し", "In Kagoshima, chicken is eaten as sashimi and tataki. It is served raw or lightly seared, with sweet Kyushu soy sauce and ginger.", "tori"),
  ("kakuni", "Kurobuta pork kakuni (braised)", "黒豚の角煮", "Kagoshima black pork, slowly braised. Fully cooked.", "kakuni"),
  ("warayaki", "Straw-seared 30-day aged beef, lean and loin", "30日熟成国産牛 赤身とロースの藁焼き食べ比べ", "Lean and loin cuts of Japanese beef aged for 30 days, seared over straw and served side by side.", "aged"),
  ("satsumaage", "Satsuma-age (fried fish cakes)", "さつま揚げの盛り合わせ", "Fish paste, shaped and deep-fried: a Kagoshima speciality.", "satsuma"),
  ("shirokuma", "Shirokuma (Kagoshima shaved ice)", "しろくま", "Shaved ice with condensed milk, fruit and sweet red beans.", "shirokuma")],
 h_more="More from the menu", more=[("Kurobuta pork shabu-shabu (per person, minimum two)", "shabu"), ("Wagyu offal hot pot (per person, minimum two)", "motsu"), ("Wagyu beef sushi, 3 pieces", "niku"), ("Sashimi, three kinds", "sashimi"),
  ("Kibinago (silver-stripe herring) sashimi", "kibinago"), ("Chicken nanban with tartar sauce", "nanban"), ("Horse meat sashimi, lean (from Kumamoto)", "basashi"), ("Kamameshi pot rice (sweet potato and minced chicken), from", "kamameshi"), ("Satsuma udon", "udon")],
 more_note="There are about 80 à la carte dishes. A menu book with English is available in the restaurant.",
 h_course="Set courses (with 2.5 hours of all-you-can-drink)", course_intro="Prices are per person, tax included, for two or more guests. Each price is offered with or without a hot pot.",
 courses=["Fuyuyoi · 10 dishes (Sunday–Thursday and holidays only)", "Fuyukaze · 11 dishes", "Fuyuutage · 12 dishes", "Minori · 12 dishes (with seared wagyu)", "Irodori · 13 dishes (with horse sashimi and seared wagyu)", "Kaori · 14 dishes (individually plated)", "Kiwami · 15 dishes (individually plated)"],
 course_notes=["On Fridays, Saturdays and days before holidays, the time limit is 2 hours.", "Without the drinks plan, each course is ¥1,000 less.", "From 26 December to 3 January, courses are ¥500 more per person.", "The drinks plan includes draft beer (The Premium Malt's), highballs, sours, Kagoshima shochu and soft drinks."],
 h_visit="Reservations and how to visit", visit=[("Without a reservation", "If a room is free, we will seat you without a reservation. When the restaurant is full we may not be able to."),
  ("By phone", "Reservations are taken by phone only, in Japanese. Your hotel's front desk may be able to call for you."),
  ("Ordering", "Courses need a reservation. If you walk in, please order à la carte.")],
 h_card="Show this to the staff", card_intro="You can show these Japanese sentences to the staff.",
 h_raw="About raw dishes", raw="Chicken sashimi, bonito tataki, horse sashimi and fish sashimi are raw or only lightly seared. If you prefer cooked dishes only, please tell the staff. Kakuni, satsuma-age, chicken nanban, shabu-shabu and pot rice are cooked.",
 h_info="Hours and access", info=[("Hours", "16:00–24:00 (last order: food 23:00, drinks 23:30)"), ("Closed", "Closed December 31 and January 1. Open every other day."),
  ("Address", "B1F, 7-1 Chuo-cho, Kagoshima City, Kagoshima 890-0053 (鹿児島県鹿児島市中央町7-1 地下1階)"), ("Access", "About 3 minutes on foot from JR Kagoshima-Chuo Station (Shinkansen). About 3 minutes from Takamibashi tram stop."),
  ("Seats", "150, all in private rooms with sunken seating. From two guests."), ("Payment", "Cash; Visa, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay; Alipay, WeChat Pay, PayPay; transit IC cards"),
  ("Smoking", "Separate smoking and non-smoking sections (partitioned). No dedicated smoking room."), ("Children", "Welcome"), ("Parking", "None. Coin-operated car parks are nearby.")],
 h_faq="Frequently asked questions", faq=[
  ("Can I walk from Kagoshima-Chuo Station?", "Yes. It is about 3 minutes on foot from JR Kagoshima-Chuo Station. The restaurant is on the first basement floor."),
  ("Do I need a reservation?", "If a room is free, we seat guests without one. Reservations are by phone only, in Japanese."),
  ("How many people do the private rooms take?", "Private rooms are for two guests or more. There are rooms for 2, 4, 6, 8 and 10."),
  ("How much is the Kurobuta pork shabu-shabu?", "À la carte it is ¥2,178 per person, tax included, with a minimum of two portions. It can also be chosen in the hot-pot versions of the ¥4,500, ¥5,000 and ¥6,000 courses."),
  ("Is there an English menu?", "Yes. A menu book with English is available in the restaurant."),
  ("Can I pay by card?", "Yes. Major credit cards, Alipay, WeChat Pay, PayPay and transit IC cards are accepted."),
  ("Is the chicken sashimi raw?", "Yes. Sashimi is raw and tataki is seared on the outside only. For cooked dishes, try kakuni, satsuma-age, chicken nanban or shabu-shabu."),
  ("What time do you close?", "We are open from 16:00 to 24:00 (closed December 31 and January 1). Last order is 23:00 for food and 23:30 for drinks.")],
 map="Open in Google Maps", ja_site="Japanese site (full menu)")

L["zh-Hant"] = dict(
 code="zh-Hant", path="zh-tw/", label="繁體中文", og="zh_TW", store="三島畜產", store_sub="三島畜産 · 鹿兒島中央站店",
 title="三島畜產｜鹿兒島中央站步行3分鐘的包廂居酒屋・黑豬涮涮鍋與鄉土料理",
 desc="距JR鹿兒島中央站步行約3分鐘。全店皆為下挖式座位的包廂，提供稻草炙燒鰹魚、薩摩土雞刺身、黑豬涮涮鍋等鹿兒島鄉土料理。保證包廂。16:00～24:00營業（12月31日、1月1日公休）。刊載菜單、價格與來店方式。",
 h1="鹿兒島中央站的包廂居酒屋", copy="獻給摯愛的鹿兒島，在地的好味道。", sub="鹿兒島中央站步行3分鐘・全席包廂",
 summary="三島畜產（三島畜産）是距JR鹿兒島中央站步行約3分鐘的包廂居酒屋，提供鹿兒島的鄉土料理：以稻草之火炙燒表面的鰹魚半敲燒、薩摩土雞刺身、黑豬涮涮鍋與角煮、現點現煮的釜飯。全店150席皆為下挖式座位（掘式暖桌）的包廂，2位起即可使用。因為只有包廂，預約一定安排包廂。營業時間16:00～24:00，12月31日與1月1日公休。",
 nav=["招牌料理", "套餐", "來店方式", "店鋪資訊", "常見問題"], tel_label="電話（日語）", tax="價格皆含稅。",
 h_dishes="招牌料理與價格", dishes=[
  ("katsuo", "稻草炙燒鰹魚半敲燒", "藁焼きカツオのたたき", "枕崎產鰹魚以稻草之火快速炙燒表面後切片，內部為生食。", "katsuo"),
  ("torisashi", "薩摩土雞刺身", "薩摩地鶏刺し", "鹿兒島有將雞肉做成刺身與半敲燒的飲食文化。為生食或僅炙燒表面，搭配九州甜醬油與薑泥。", "tori"),
  ("kakuni", "黑豬角煮（滷肉）", "黒豚の角煮", "鹿兒島黑豬長時間燉煮而成，為全熟料理。", "kakuni"),
  ("warayaki", "30日熟成日本國產牛 稻草炙燒（瘦肉與里肌）", "30日熟成国産牛 赤身とロースの藁焼き食べ比べ", "熟成30日的日本國產牛瘦肉與里肌，以稻草炙燒後一同上桌。", "aged"),
  ("satsumaage", "薩摩炸魚餅拼盤", "さつま揚げの盛り合わせ", "魚漿塑形後油炸，是鹿兒島的名產。", "satsuma"),
  ("shirokuma", "白熊冰（鹿兒島刨冰）", "しろくま", "淋上煉乳的刨冰，搭配水果與紅豆。", "shirokuma")],
 h_more="其他料理", more=[("黑豬涮涮鍋（1人份，2人份起）", "shabu"), ("和牛牛腸鍋（1人份，2人份起）", "motsu"), ("黑毛和牛握壽司 3貫", "niku"), ("生魚片三種拼盤", "sashimi"),
  ("丁香魚（黍魚子）刺身", "kibinago"), ("南蠻炸雞（塔塔醬）", "nanban"), ("馬肉刺身 瘦肉（熊本直送）", "basashi"), ("釜飯（地瓜與雞肉鬆）起", "kamameshi"), ("薩摩烏龍麵", "udon")],
 more_note="單點料理約有80種。店內備有附英文的菜單，沒有中文菜單。",
 h_course="套餐（含2.5小時飲料無限暢飲）", course_intro="價格為每位含稅，2位起可預約。每個價位皆可選擇無鍋物或有鍋物的內容。",
 courses=["冬宵套餐・10道（限週日至週四及國定假日）", "冬風套餐・11道", "冬宴套餐・12道", "實套餐・12道（含炙燒黑毛和牛）", "彩套餐・13道（含馬肉刺身、炙燒黑毛和牛）", "薰套餐・14道（每位個別盛盤）", "極套餐・15道（每位個別盛盤）"],
 course_notes=["週五、週六及假日前一天為2小時制。", "不含暢飲、僅用餐時，套餐價格減1,000日圓。", "12月26日至1月3日，套餐每位加收500日圓。", "暢飲內容包含生啤酒（The Premium Malt's）、Highball、沙瓦、鹿兒島燒酎及無酒精飲料。"],
 h_visit="預約與來店方式", visit=[("不預約直接來店", "有空位時，不預約也可入座。客滿時可能無法接待。"),
  ("電話預約", "僅接受電話預約，以日語應對。也可以請住宿飯店的櫃檯代為致電。"),
  ("點餐", "套餐需事先預約。未預約來店時請單點。")],
 h_card="請出示給店員", card_intro="將下列日文出示給店員即可。",
 h_raw="關於生食料理", raw="雞肉刺身、鰹魚半敲燒、馬肉刺身、生魚片為生食或僅炙燒表面的料理。若只想吃熟食，請告知店員。角煮、薩摩炸魚餅、南蠻炸雞、涮涮鍋、釜飯為熟食。",
 h_info="店鋪資訊", info=[("營業時間", "16:00～24:00（最後點餐：料理23:00、飲料23:30）"), ("公休", "12月31日、1月1日公休。其他日子每天營業。"),
  ("地址", "鹿児島県鹿児島市中央町7-1 地下1階（鹿兒島市中央町7-1 地下1樓）"), ("交通", "JR鹿兒島中央站步行約3分鐘。路面電車高見橋站步行約3分鐘。"),
  ("座位", "150席，全為下挖式座位的包廂。2位起。"), ("付款方式", "現金、信用卡（VISA、Mastercard、JCB、AMEX、Diners、Discover、銀聯）、支付寶、微信支付、PayPay、交通IC卡"),
  ("吸菸", "分菸（有隔間），無吸菸專用室"), ("兒童", "可攜帶兒童"), ("停車場", "無專用停車場（請利用附近的投幣式停車場）")],
 h_faq="常見問題", faq=[
  ("從鹿兒島中央站可以走路到嗎？", "可以。距JR鹿兒島中央站步行約3分鐘，店鋪位於大樓地下1樓。"),
  ("沒有預約可以去嗎？", "有空位時可以入座。預約僅接受電話（日語）。"),
  ("包廂幾位起可以使用？", "2位起。有2位、4位、6位、8位、10位用的包廂。"),
  ("黑豬涮涮鍋多少錢？", "單點每人份2,178日圓（含稅），2人份起。也可在4,500、5,000、6,000日圓套餐的有鍋物內容中選擇。"),
  ("有中文菜單嗎？", "沒有中文菜單。店內有附英文的菜單，本頁以中文列出招牌料理與價格。"),
  ("可以刷卡或用行動支付嗎？", "可以使用信用卡、銀聯、支付寶、微信支付、PayPay、交通IC卡。"),
  ("雞肉刺身是生的嗎？", "是的。刺身為生食，半敲燒僅炙燒表面。想吃熟食的話，推薦角煮、薩摩炸魚餅、南蠻炸雞、涮涮鍋。"),
  ("營業到幾點？", "16:00至24:00（12月31日、1月1日公休）。料理最後點餐23:00，飲料23:30。")],
 map="在Google地圖開啟", ja_site="日文網站（完整菜單）")

# 簡体字は繁体字から変換して作る（ビルド時に opencc を使う。無ければ zh_cn_cache.json を読む）
import json, os
_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "zh_cn_cache.json")
try:
    from opencc import OpenCC
    _cc = OpenCC("tw2sp")
    _memo = {}
    def _cn(s):
        t = _cc.convert(s)
        for a, b in (("日圆", "日元"), ("行动支付", "手机支付"), ("国定假日", "法定节假日"), ("饭店的柜台", "酒店前台"), ("路面电车", "有轨电车"), ("无固定公休", "无固定休息日"), ("公休", "休息日"), ("炙烧", "炙烤"), ("个别盛盘", "单独装盘"), ("地瓜", "红薯"), ("乌龙面", "乌冬面"), ("沙瓦", "沙瓦酒")):
            t = t.replace(a, b)
        _memo[s] = t
        return t
except ImportError:
    _memo = json.load(open(_CACHE, encoding="utf-8"))
    def _cn(s):
        return _memo[s]

def _conv(v):
    if isinstance(v, str): return _cn(v)
    if isinstance(v, tuple): return tuple(_conv(x) for x in v)
    if isinstance(v, list): return [_conv(x) for x in v]
    return v

_tw = L["zh-Hant"]
L["zh-Hans"] = {k: _conv(v) for k, v in _tw.items()}
L["zh-Hans"].update(code="zh-Hans", path="zh-cn/", label="简体中文", og="zh_CN", store_sub="三島畜産 · 鹿儿岛中央站店")
# 日本語の原文（料理名・住所）は変換しない
L["zh-Hans"]["dishes"] = [(a, _cn(b), c0, _cn(d), p) for (a, b, c0, d, p), (_, _, c0_, _, _) in zip(_tw["dishes"], _tw["dishes"])]
L["zh-Hans"]["info"] = [(_cn(k), _cn(v) if "鹿児島県" not in v else "鹿児島県鹿児島市中央町7-1 地下1階（鹿儿岛市中央町7-1 地下1层）") for k, v in _tw["info"]]
L["zh-Hans"]["summary"] = _cn(_tw["summary"]).replace("三岛畜产（三岛畜产）", "三岛畜产（三島畜産）")
L["zh-Hans"]["store"] = "三岛畜产"

# 店員に見せる日本語カード（各言語の訳つき）
CARD = [
 ("予約していません。＿名です。席はありますか。", {"ko": "예약하지 않았습니다. ＿명입니다. 자리가 있나요?", "en": "We have no reservation. We are ＿ people. Do you have a table?", "zh-Hant": "我們沒有預約，共＿位。請問有位子嗎？", "zh-Hans": "我们没有预约，共＿位。请问有位子吗？"}),
 ("単品で注文します。", {"ko": "단품으로 주문하겠습니다.", "en": "We will order à la carte.", "zh-Hant": "我們要單點。", "zh-Hans": "我们要单点。"}),
 ("英語のメニューをください。", {"ko": "영어 메뉴판을 주세요.", "en": "May we have the English menu?", "zh-Hant": "請給我們英文菜單。", "zh-Hans": "请给我们英文菜单。"}),
 ("生のものは食べられません。火の通った料理をお願いします。", {"ko": "날것은 먹지 못합니다. 익힌 요리로 부탁합니다.", "en": "We cannot eat raw food. Cooked dishes only, please.", "zh-Hant": "我們不吃生食，請給我們熟食。", "zh-Hans": "我们不吃生食，请给我们熟食。"}),
 ("お会計をお願いします。カードで払えますか。", {"ko": "계산 부탁합니다. 카드로 결제할 수 있나요?", "en": "The bill, please. Can we pay by card?", "zh-Hant": "麻煩結帳，可以刷卡嗎？", "zh-Hans": "麻烦结账，可以刷卡吗？"}),
]

for _k in CARD:
    pass
try:
    json.dump(_memo, open(_CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
except Exception:
    pass
