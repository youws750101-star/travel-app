import datetime
import re

GLOBAL_TIER_CITIES = {
    "台灣": ["台北", "台中", "高雄", "花蓮", "台東", "台南", "宜蘭", "南投(日月潭/清境)", "澎湖"],
    "日本": ["東京", "大阪", "京都", "札幌(北海道)", "福岡(九州)", "沖繩", "名古屋", "橫濱", "仙台"],
    "韓國": ["首爾", "釜山", "濟州島", "仁川", "大邱", "慶州"],
    "泰國": ["曼谷", "清邁", "普吉島", "芭達雅", "蘇美島"],
    "新加坡": ["新加坡市", "聖桃沙"],
    "越南": ["河內", "胡志明市", "峴港", "下龍灣", "富國島"],
    "馬來西亞": ["吉隆坡", "檳城", "沙巴(亞庇)"],
    "中國": ["北京", "上海", "廣州", "深圳", "成都", "西安", "杭州"],
    "法國": ["巴黎", "尼斯", "里昂", "馬賽", "斯特拉斯堡"],
    "義大利": ["羅馬", "米蘭", "威尼斯", "佛羅倫斯", "拿坡里"],
    "瑞士": ["蘇黎世", "日內瓦", "琉森", "策馬特", "因特拉肯"],
    "英國": ["倫敦", "愛丁堡", "曼徹斯特", "牛津", "劍橋"],
    "德國": ["柏林", "慕尼黑", "法蘭克福", "漢堡", "科隆"],
    "西班牙": ["巴塞隆納", "馬德里", "塞維亞", "瓦倫西亞"],
    "荷蘭": ["阿姆斯特丹", "鹿特丹", "羊角村"],
    "奧地利": ["維也納", "薩爾斯堡", "哈修塔特"],
    "捷克": ["布拉格", "庫倫洛夫(CK小鎮)"],
    "美國": ["紐約", "洛杉磯", "舊金山", "拉斯維加斯", "西雅圖", "夏威夷"],
    "加拿大": ["溫哥華", "多倫多", "蒙特利爾", "班夫"],
    "墨西哥": ["墨西哥城", "坎昆"],
    "澳洲": ["雪梨", "墨爾本", "布里斯本", "黃金海岸"],
    "紐西蘭": ["奧克蘭", "皇后鎮", "基督城"]
}

MONTH_SEASON_MAP = {
    "1月": "冬季 (雪景/避寒/溫泉)",
    "2月": "冬季 (賞雪/過年春節/賞櫻預告)",
    "3月": "春季 (春暖花開/春櫻初綻)",
    "4月": "春季 (盛櫻時節/清明連假)",
    "5月": "春季 (立夏初綠/端午舒適)",
    "6月": "初夏 (紫陽花季/避暑漫遊)",
    "7月": "暑期夏季 (夏日花火/海島戲水)",
    "8月": "暑期盛夏 (盛夏祭典/高山避暑)",
    "9月": "秋季 (早秋微涼/中秋連假)",
    "10月": "秋季 (秋高氣爽/國慶/賞楓盛期)",
    "11月": "深秋 (銀杏/紅葉賞楓大盛期)",
    "12月": "冬季 (聖誕節慶/跨年倒數/雪景)"
}

IMAGE_FILES = {
    "cover_banner": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_cover_banner_1787833828225.jpg",
    "attraction_highlight": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\attraction_highlight_1787833843216.jpg",
    "hotel_dining": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\hotel_dining_experience_1787833881161.jpg",
    "sticker_passport": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_sticker_passport_1787833980507.jpg",
    "sticker_hotel": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_sticker_hotel_1787833996404.jpg",
    "illustration_itinerary": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\illustration_itinerary_map_1787834117327.jpg",
    "illustration_packing": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\illustration_packing_checklist_1787834133978.jpg"
}

ATTRACTION_KNOWLEDGE_BASE = {
    "清水寺": {
        "name": "京都 清水寺 (Kiyomizu-dera)",
        "city": "京都",
        "history": "始建於西元 778 年（平安時代初期），為京都最古老的寺院之一，1994 年列入聯合國教科文組織世界文化遺產。",
        "significance": "日本國寶級古蹟與文化瑰寶，著名「清水舞台」全由 139 根巨型櫸木柱交錯支撐，完全未用一根釘子，代表日本傳統木造建築最高工藝。",
        "value": "登臨清水舞台可俯瞰京都市區全景；四季絕美，春季吉野櫻盛開、秋季萬株楓紅如火，為四季必造訪的米其林三星名勝。",
        "precautions": "古蹟園區階梯較多，請穿著舒適健走鞋；境內全面禁煙，本堂與特定文物殿堂禁止使用閃光燈與腳架。"
    },
    "東京晴空塔": {
        "name": "東京晴空塔 (Tokyo Skytree)",
        "city": "東京",
        "history": "於 2012 年完工啟用，取代東京鐵塔成為東京嶄新的地標性廣播電波塔。",
        "significance": "塔高 634 公尺，為世界第一高自立式電波塔、世界第二高人工構造物，展現日本頂尖抗震結構技術與現代科技成果。",
        "value": "展望台（350m & 450m）提供 360 度無死角展望，晴朗時可遠眺富士山全景；底部結合大型購物中心 Solamachi，滿足觀景與採購雙重體驗。",
        "precautions": "熱門時段需預先訂票以避免排隊；展望台強風時部分開放區域可能進行管制；請保管好隨身貴重物品。"
    },
    "大阪城": {
        "name": "大阪城天守閣 (Osaka Castle)",
        "city": "大阪",
        "history": "西元 1583 年由豐臣秀吉始建，歷史上經歷多次戰火與重修，現存天守閣於 1931 年以鋼筋水泥重建，內部為博物館。",
        "significance": "日本三大名城之一，安土桃山時代與江戶時代歷史變遷的權力象徵，保存巨大護城河與雄偉石垣古牆。",
        "value": "天守閣 8 樓展望台可俯瞰整個大阪城公園與現代摩天大樓景致；公園內栽種上千株櫻花與梅花，是兼具歷史教育與自然風景的名勝。",
        "precautions": "進入天守閣參觀需購買門票，內部提供電梯供行動不便者使用；護照可享部分優惠；公園範圍廣闊請注意步調。"
    },
    "艾菲爾鐵塔": {
        "name": "巴黎 艾菲爾鐵塔 (Eiffel Tower)",
        "city": "巴黎",
        "history": "由居斯塔夫·艾菲爾設計，為慶祝 1889 年法國大革命百週年世界博覽會而建造。",
        "significance": "法國巴黎最具代表性的標誌性地標，亦是 19 世紀工業革命鍛鐵建築工程學的偉大傑作。",
        "value": "登塔可俯瞰塞納河畔與巴黎全城放射狀浪漫街景；夜晚每逢整點有耀眼的金黃燈光秀表演，到訪價值極高。",
        "precautions": "現場安檢嚴格，請勿攜帶大型行李或危險物品；周邊人潮密集，請時刻提防安檢區與周邊之扒手與強推銷行為。"
    },
    "羅馬競技場": {
        "name": "羅馬 圓形競技場 (Colosseum)",
        "city": "羅馬",
        "history": "建於西元 72 年至 80 年間（古羅馬帝國弗拉維王朝），為古羅馬規模最大的圓形角鬥場。",
        "significance": "世界新七大奇蹟之一與世界文化遺產，展示古羅馬帝國卓越的拱門建築學、地下機械工程與社會娛樂制度。",
        "value": "親臨兩千年前的角鬥場地下地下室與看台，感受古羅馬壯麗歷史震憾，為歐洲文化尋根不可錯過的經典地標。",
        "precautions": "必須預先進行實名制門票預約；戶外曝曬無遮蔽，請做好防曬與補充水分；請遵照指定動線參觀。"
    },
    "琉森卡貝爾橋": {
        "name": "琉森 卡貝爾水塔木橋 (Chapel Bridge)",
        "city": "琉森",
        "history": "始建於西元 1333 年，為歐洲現存最古老的木造遮頂橋樑，橋身橫跨羅伊斯河。",
        "significance": "瑞士琉森的地標，橋廊內梁樑上繪有 17 世紀描繪琉森歷史與聖人事蹟的珍貴彩色木板畫。",
        "value": "木橋與八角形水塔相映成趣，背景為天鵝悠游的湖光山色與阿爾卑斯山雪峰，極具浪漫與歷史拍照價值。",
        "precautions": "全橋為木質結構嚴禁煙火；漫步木橋時請尊重當地居民與天鵝生態，勿隨意餵食水鳥。"
    },
    "日月潭": {
        "name": "南投 日月潭國家風景區 (Sun Moon Lake)",
        "city": "南投",
        "history": "台灣最大的天然半月形湖泊，舊稱水沙連，為邵族傳統原住民文化聚落所在地。",
        "significance": "台灣著名的雙潭自然景觀（日潭與月潭），擁有高山湖泊生態、水力發電歷史與原住民傳統文化豐富底蘊。",
        "value": "獲選為美媒 CNN 評比「全球十大最美自行車道」之一；搭乘環湖遊艇或日月潭纜車，可由不同視角欣賞水煙繚繞的高山湖光山色。",
        "precautions": "騎乘自行車請注意沿途坡度與行人；搭乘遊艇請穿戴救生衣；假日人潮較多建議早晨漫步感受晨霧靈氣。"
    },
    "太魯閣": {
        "name": "花蓮 太魯閣國家公園 (Taroko National Park)",
        "city": "花蓮",
        "history": "成立於 1986 年，以立霧溪切穿大理岩形成的大峽谷地形聞名世界。",
        "significance": "台灣享譽國際的自然地質奇觀，世界少見的高聳大理岩峽谷，保存豐富的生物多樣性與太魯閣族人文歷史。",
        "value": "造訪燕子口、九曲洞與長春祠，親眼目睹鬼斧神工的峭壁景致，感受地質造山運動的壯麗震憾。",
        "precautions": "峽谷地形偶有落石風險，特定步道區請配戴安全防護頭盔；落實「無痕山林」規範，不留垃圾。"
    }
}


def get_attraction_details_by_locations(countries: list, cities: list, custom_city: str, where_text: str) -> list:
    matched_attractions = []
    text_to_search = f"{' '.join(countries)} {' '.join(cities)} {custom_city} {where_text}"

    for key, info in ATTRACTION_KNOWLEDGE_BASE.items():
        if key in text_to_search or info['city'] in text_to_search:
            matched_attractions.append(info)

    if len(matched_attractions) < 3:
        all_cities = list(dict.fromkeys(cities + parse_multi_select(custom_city)))
        for c in all_cities:
            if len(matched_attractions) >= 4:
                break
            already_in = any(item['city'] == c for item in matched_attractions)
            if not already_in:
                matched_attractions.append({
                    "name": f"{c} 核心歷史名勝與精華園區",
                    "city": c,
                    "history": f"【{c}】具有深厚的歷史文化底蘊與獨特的地理演化背景，為當地發展的重要核心點位。",
                    "significance": f"為【{c}】地區指標性旅遊與文化名勝，展現當地最具代表性的建築風格、地景藝術與人文風情。",
                    "value": f"提供極高的觀光到訪價值，能深度體驗【{c}】當地地道美饌、名勝視角與人文散策樂趣。",
                    "precautions": f"參觀時請遵循當地景區規範；遵守環境衛生與拍照安全限制；攜帶隨身貴重物品。"
                })

    return matched_attractions[:4]


def get_suggested_why_by_who(who_text: str) -> str:
    w = who_text.lower() if who_text else ""
    if any(k in w for k in ["公司", "主管", "員工", "同仁", "企業", "團隊", "獎勵", "研發"]):
        return "獎勵績優同仁辛勞，促進跨部門默契與團隊凝聚力，舒緩工作壓力並提升企業向心力"
    elif any(k in w for k in ["家族", "家庭", "親友", "長輩", "孩子", "三代", "親情"]):
        return "促進家族成員親情交流，陪伴長輩與孩子共享溫馨時光，締造跨世代美好旅遊回憶"
    elif any(k in w for k in ["畢業", "學生", "同學", "校友", "社團", "青年"]):
        return "慶祝青春畢業里程碑，拓展國際視野與團隊合作精神，留下永恆珍貴的校園時光"
    elif any(k in w for k in ["vip", "貴賓", "客戶", "廠商", "合作夥伴", "商業"]):
        return "深化戰略合作夥伴關係，表達誠摯感謝，展示企業專業實力並共商未來長期合作契機"
    elif any(k in w for k in ["情侶", "夫妻", "蜜月", "週年", "紀念日"]):
        return "慶祝浪漫蜜月與特別紀念日，重溫兩情相悅時光，享受頂級私密與放鬆的浪漫假期"
    elif any(k in w for k in ["銀髮", "樂齡", "長者", "退休"]):
        return "漫活養生，豐富樂齡生活體驗，在無障礙舒適行程中促進身心健康與同好交流"
    else:
        return "放鬆身心體驗異國人文美景，促進成員情感交流，提升旅遊滿意度與團隊凝聚力"


def get_latest_entry_and_health_policies(continent: str, countries: list) -> dict:
    countries_str = " ".join(countries)
    if "日本" in countries_str:
        return {
            "entry_visa": "宿/邊境政策：Visit Japan Web 入境二合一單一 QR Code 快速通關認證",
            "visa_policy": "台灣護照享 90 天免簽證待遇，護照效期需自返國當日算起 6 個月以上",
            "health_control": "全面取消 PCR 陰性證明，境內自主健康管理，大眾運輸建議自主配戴口罩",
            "tax_and_customs": "推行免稅現場電子查驗新制，嚴禁攜帶未申報之肉製品與管制品"
        }
    elif continent == "歐洲" or any(c in countries_str for c in ["法國", "義大利", "瑞士", "英國", "德國", "西班牙"]):
        return {
            "entry_visa": "歐盟 EES 生物辨識入境系統與 ETIAS 免簽電子許可認證新制",
            "visa_policy": "申根免簽 180 天內停留 90 天，備妥回程機票與飯店預約憑證",
            "health_control": "全面取消入境管制，建議投保含海外突發疾病醫療保險 (建議額度 EUR 30,000)",
            "tax_and_customs": "購物滿額索取 Tax-Free 單據，離境於海關或 PABLO 電子驗證機退稅"
        }
    elif "韓國" in countries_str:
        return {
            "entry_visa": "K-ETA 電子旅行許可與登機前 Q-Code 線上健康填報認證",
            "visa_policy": "持台灣護照享 90 天免簽證停留待遇",
            "health_control": "解除邊境隔離限制，提供 24 小時外國人醫療諮詢專線服務",
            "tax_and_customs": "各大百貨與超市提供現場直接扣減消費稅服務"
        }
    elif "泰國" in countries_str:
        return {
            "entry_visa": "泰國最新延長台灣旅客免簽證停留待遇 (最高可停留 60 天)",
            "visa_policy": "需備妥返程機票與每人不少於 20,000 泰銖等值現金備查",
            "health_control": "無隔離要求，室內外視個人需求配戴口罩，注意夏季防蚊",
            "tax_and_customs": "嚴禁攜帶電子煙與未申報之管制藥品入境"
        }
    elif continent == "美洲" or "美國" in countries_str or "加拿大" in countries_str:
        return {
            "entry_visa": "美國 ESTA / 加拿大 eTA 電子授權新認證 (出發前 72 小時完成)",
            "visa_policy": "ESTA 授權效期 2 年，每次停留最多 90 天",
            "health_control": "全面取消疫苗證明要求，建議攜帶英文版海外醫療險憑證",
            "tax_and_customs": "嚴禁攜帶新鮮水果、肉類及未申報之超過 10,000 美元現金"
        }
    else:
        return {
            "entry_visa": "國內線航班與台鐵/高鐵搭乘需隨身攜帶身分證與健保卡",
            "visa_policy": "即時掌握蘇花、南迴公路與省道公路局通車狀況與替代備案",
            "health_control": "國家公園與步道配合氣象署豪雨警報啟動預警性封閉備案",
            "tax_and_customs": "全團餐宿均可開立公司抬頭與統一編號發票以供報帳憑核"
        }


def parse_multi_select(value):
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    if isinstance(value, str):
        items = re.split(r'[,;、\s]+', value)
        return [i.strip() for i in items if i.strip()]
    return []


def calculate_min_days_recommendation(departure_loc: str, continent: str, countries: list) -> dict:
    dest_str = " ".join(countries)
    if continent in ["歐洲", "美洲", "大洋洲", "非洲"] or any(c in dest_str for c in ["法國", "義大利", "瑞士", "英國", "德國", "美國", "加拿大", "澳洲", "紐西蘭"]):
        return {
            "min_days": 6,
            "min_nights": 5,
            "transit_hours": "往返飛行與過境約 24~30 小時 (雙向約需 2 天航程)",
            "min_days_str": "6 天 5 夜",
            "suggested_options": ["6 天 5 夜", "7 天 6 夜 (推薦)", "8 天 7 夜", "9 天 8 夜", "10 天 9 夜", "12 天 11 夜"]
        }
    elif continent == "亞洲" and any(c in dest_str for c in ["日本", "韓國", "泰國", "越南", "新加坡", "馬來西亞", "中國"]):
        return {
            "min_days": 4,
            "min_nights": 3,
            "transit_hours": "往返航班與機場接駁約 8~12 小時 (雙向約需 1~1.5 天航程)",
            "min_days_str": "4 天 3 夜",
            "suggested_options": ["4 天 3 夜 (精簡)", "5 天 4 夜 (推薦)", "6 天 5 夜", "7 天 6 夜"]
        }
    elif "花蓮" in dest_str or "台東" in dest_str or "花東" in dest_str or "澎湖" in dest_str or "金門" in dest_str:
        return {
            "min_days": 3,
            "min_nights": 2,
            "transit_hours": "往返車程/船程/台鐵約 6~8 小時",
            "min_days_str": "3 天 2 夜",
            "suggested_options": ["3 天 2 夜 (推薦)", "4 天 3 夜", "5 天 4 夜"]
        }
    else:
        return {
            "min_days": 2,
            "min_nights": 1,
            "transit_hours": "往返車程約 3~5 小時",
            "min_days_str": "2 天 1 夜",
            "suggested_options": ["2 天 1 夜", "3 天 2 夜 (推薦)", "4 天 3 夜"]
        }


def sanitize_multi_country_data(raw_data: dict) -> dict:
    departure_loc = raw_data.get('departure_loc', '台北 (桃園國際機場 / 台北車站)').strip()
    continent = raw_data.get('continent', '亞洲').strip()
    
    travel_month = raw_data.get('travel_month', '10月').strip()
    season_desc = MONTH_SEASON_MAP.get(travel_month, "舒適旅遊季")
    month_info = f"{travel_month} ({season_desc})"

    raw_countries = parse_multi_select(raw_data.get('countries') or raw_data.get('country') or '日本')
    raw_cities = parse_multi_select(raw_data.get('cities') or raw_data.get('city') or '東京, 大阪')

    custom_country_input = raw_data.get('custom_country', '').strip()
    if custom_country_input:
        custom_countries = parse_multi_select(custom_country_input)
        raw_countries.extend(custom_countries)
        raw_countries = list(dict.fromkeys(raw_countries))

    if not raw_countries:
        raw_countries = ["日本"]

    custom_city_input = raw_data.get('custom_city', '').strip()
    if custom_city_input:
        custom_cities = parse_multi_select(custom_city_input)
        raw_cities.extend(custom_cities)
        raw_cities = list(dict.fromkeys(raw_cities))

    if not raw_cities:
        first_c = raw_countries[0]
        raw_cities = GLOBAL_TIER_CITIES.get(first_c, ["重點城市"])[:3]

    countries_str = " + ".join(raw_countries)
    cities_str = "、".join(raw_cities)
    is_multi_country = len(raw_countries) > 1

    policy_data = get_latest_entry_and_health_policies(continent, raw_countries)
    day_calc = calculate_min_days_recommendation(departure_loc, continent, raw_countries)
    
    raw_where = raw_data.get('where', '').strip()
    attraction_details = get_attraction_details_by_locations(raw_countries, raw_cities, custom_city_input, raw_where)

    raw_when = raw_data.get('when', '').strip()
    days_match = re.search(r'(\d+)\s*天', raw_when)
    input_days = int(days_match.group(1)) if days_match else 0

    if input_days < day_calc['min_days']:
        when = day_calc['suggested_options'][1] if len(day_calc['suggested_options']) > 1 else day_calc['min_days_str']
    else:
        when = raw_when if raw_when else day_calc['min_days_str']

    transport_mode = raw_data.get('transport_mode', '').strip()
    if not transport_mode:
        transport_mode = "專屬豪華巴士 + 機場接駁" if not is_multi_country else "國際雙飛航班 + 跨國高鐵/專車"

    hotel_stars_list = parse_multi_select(raw_data.get('hotel_stars') or ['五星級飯店 (5-Star)'])
    hotel_stars_str = " / ".join(hotel_stars_list) if hotel_stars_list else '四星級以上優質飯店'

    veg_count_raw = raw_data.get('vegetarian_count', '0')
    veg_type = raw_data.get('vegetarian_type', '蛋奶素').strip()
    try:
        veg_count = int(veg_count_raw)
    except (ValueError, TypeError):
        veg_count = 0

    vegetarian_info = f"茹素共 {veg_count} 位 ({veg_type})" if veg_count > 0 else "無特別素食需求"

    who = raw_data.get('who', '貴公司全體同仁與家屬').strip()
    raw_what = raw_data.get('what', '').strip()
    material = raw_data.get('material', '').strip()
    how = raw_data.get('how', f'步調舒適悠閒，美饌享受 ({vegetarian_info})').strip()
    
    raw_why = raw_data.get('why', '').strip()
    suggested_why = get_suggested_why_by_who(who)
    why = raw_why if raw_why and len(raw_why) > 3 else suggested_why

    raw_notes = raw_data.get('notes', '').strip()
    additions = raw_data.get('additions', '').strip()

    notes = f"出發地：【{departure_loc}】。預計 {month_info} 出發。{vegetarian_info}。{raw_notes}".strip('。')

    if is_multi_country:
        default_what = f"【{departure_loc}出發】{continent}【{countries_str}】{travel_month}跨國多城尊榮巡禮"
        default_where = f"從【{departure_loc}】出發，橫跨 {countries_str} 等國核心城市 ({cities_str})"
    else:
        country_single = raw_countries[0]
        default_what = f"【{departure_loc}出發】{country_single}【{cities_str}】{travel_month}一二線名城深度尊榮之旅"
        default_where = f"從【{departure_loc}】出發前往 {country_single} ({cities_str}) 名勝地標"

    what = raw_what if raw_what and len(raw_what) > 3 else default_what
    where = raw_where if raw_where and len(raw_where) > 3 else default_where

    if not material:
        material = f"預算充足，含【{departure_loc}】全程往返【{transport_mode}】與【{hotel_stars_str}】入住"

    return {
        "departure_loc": departure_loc,
        "continent": continent,
        "countries": raw_countries,
        "countries_str": countries_str,
        "cities": raw_cities,
        "cities_str": cities_str,
        "is_multi_country": is_multi_country,
        "travel_month": travel_month,
        "season_desc": season_desc,
        "month_info": month_info,
        "day_calc": day_calc,
        "policy_data": policy_data,
        "attraction_details": attraction_details,
        "transport_mode": transport_mode,
        "hotel_stars_str": hotel_stars_str,
        "hotel_stars_list": hotel_stars_list,
        "veg_count": veg_count,
        "veg_type": veg_type,
        "vegetarian_info": vegetarian_info,
        "who": who,
        "what": what,
        "when": when,
        "where": where,
        "material": material,
        "how": how,
        "why": why,
        "notes": notes,
        "additions": additions
    }


def build_custom_itinerary(clean_data: dict) -> list:
    departure_loc = clean_data['departure_loc']
    countries = clean_data['countries']
    cities = clean_data['cities']
    transport_mode = clean_data['transport_mode']
    hotel_stars_list = clean_data['hotel_stars_list']
    veg_count = clean_data['veg_count']
    veg_type = clean_data['veg_type']
    travel_month = clean_data['travel_month']
    season_desc = clean_data['season_desc']
    when_str = clean_data['when']

    days_match = re.search(r'(\d+)\s*天', when_str)
    days_count = int(days_match.group(1)) if days_match else 5
    if days_count < 1: days_count = 1
    if days_count > 15: days_count = 15

    if "冬" in season_desc or travel_month in ["12月", "1月", "2月"]:
        season_tip = f"【{travel_month}冬季提示】氣溫較低/保暖衣物不可少，早晚注意溫差防寒。"
    elif "春" in season_desc or travel_month in ["3月", "4月", "5月"]:
        season_tip = f"【{travel_month}春季提示】氣候宜人，建議穿著輕便多層次衣物。"
    elif "夏" in season_desc or travel_month in ["6月", "7月", "8月"]:
        season_tip = f"【{travel_month}夏季提示】陽光充沛，請做好防曬、攜帶遮陽帽與防蚊備品。"
    else:
        season_tip = f"【{travel_month}秋季提示】秋高氣爽，建議隨身攜帶保暖外套。"

    result_days = []
    num_cities = len(cities)
    num_countries = len(countries)

    for d in range(1, days_count + 1):
        c_idx = (d - 1) % num_cities
        curr_city = cities[c_idx]
        country_idx = (d - 1) % num_countries
        curr_country = countries[country_idx]

        star_name = hotel_stars_list[0] if hotel_stars_list else "四星級以上優質飯店"
        veg_lunch_text = f" (含 {veg_count} 份獨立{veg_type}餐)" if veg_count > 0 else ""
        veg_dinner_text = f" (含 {veg_count} 份獨立{veg_type}餐)" if veg_count > 0 else ""

        if d == 1:
            result_days.append({
                "day": 1,
                "title": f"第 1 天：【{departure_loc} 出發】➔ 搭乘【{transport_mode}】➔ 抵達【{curr_country} {curr_city}】➔ 名勝巡禮 ➔ 迎賓晚宴",
                "morning": f"於【{departure_loc}】指定地點集合 ➔ 搭乘【{transport_mode}】前往【{curr_country}】➔ 專車抵達【{curr_city}】",
                "lunch": f"機上精緻餐點 / 途中迎賓午餐{veg_lunch_text}",
                "afternoon": f"遊覽【{curr_city}】代表性歷史地標 ➔ 專人導覽剖析歷史文化 ➔ 辦理【{star_name}】Check-in",
                "dinner": f"【{curr_city}特色名店】迎賓晚宴{veg_dinner_text}",
                "hotel": f"{curr_city} {star_name}",
                "notes": f"請於【{departure_loc}】集合時間準時報到。隨身攜帶證件。{season_tip}"
            })
        elif d == days_count:
            result_days.append({
                "day": d,
                "title": f"第 {d} 天：【{curr_country} {curr_city}】晨間漫活 ➔ 伴手禮採購 ➔ 搭乘【{transport_mode}】返抵【{departure_loc}】",
                "morning": f"【{star_name}】享用早餐 ➔ 【{curr_city}】特色文創商圈散策",
                "lunch": f"【{curr_city}在地名店】道地風味午餐{veg_lunch_text}",
                "afternoon": f"【{curr_city}名特產中心】伴手禮採購 ➔ 搭乘【{transport_mode}】返回【{departure_loc}】",
                "dinner": "車上/途中發放精緻餐盒",
                "hotel": f"返抵【{departure_loc}】溫馨的家",
                "notes": "返程請仔細檢查隨身行李與貴重物品。"
            })
        else:
            is_transition = (num_countries > 1 and d > 1 and (d - 1) % num_countries != 0)
            if is_transition:
                prev_country = countries[(country_idx - 1) % num_countries]
                result_days.append({
                    "day": d,
                    "title": f"第 {d} 天：【跨國/跨城移動】{prev_country} ➔ 搭乘【{transport_mode}】➔ 抵達【{curr_country} {curr_city}】",
                    "morning": f"飯店早餐 ➔ 辦理退房 ➔ 搭乘【{transport_mode}】前往【{curr_country} {curr_city}】",
                    "lunch": f"過境途經餐廳名菜{veg_lunch_text}",
                    "afternoon": f"抵達【{curr_city}】➔ 參訪【{travel_month}】代表性歷史/自然景區 ➔ 飯店 Check-in",
                    "dinner": f"【{curr_city}主題餐廳】晚餐{veg_dinner_text}",
                    "hotel": f"{curr_city} {star_name}",
                    "notes": f"跨國過境請隨身保管證件。{season_tip}"
                })
            else:
                result_days.append({
                    "day": d,
                    "title": f"第 {d} 天：【{curr_country} {curr_city}】{travel_month}深度主題巡禮 ➔ 名勝漫遊",
                    "morning": f"飯店早餐 ➔ 參訪【{curr_city}】{travel_month}最佳景色園區與歷史遺跡",
                    "lunch": f"【{curr_city}評鑑佳餚】在地特色合菜/定食{veg_lunch_text}",
                    "afternoon": f"【{curr_city}】主題體驗活動 ➔ 知名地標散策拍照導覽",
                    "dinner": f"【{curr_city}主題餐廳】星光晚宴{veg_dinner_text}",
                    "hotel": f"{curr_city} {star_name}",
                    "notes": f"請穿著舒適休閒鞋。{season_tip}"
                })
    return result_days


def generate_proposal(raw_data: dict) -> dict:
    clean_data = sanitize_multi_country_data(raw_data)

    departure_loc = clean_data['departure_loc']
    continent = clean_data['continent']
    countries_str = clean_data['countries_str']
    cities_str = clean_data['cities_str']
    is_multi_country = clean_data['is_multi_country']
    travel_month = clean_data['travel_month']
    month_info = clean_data['month_info']
    day_calc = clean_data['day_calc']
    policy_data = clean_data['policy_data']
    attraction_details = clean_data['attraction_details']
    transport_mode = clean_data['transport_mode']
    hotel_stars_str = clean_data['hotel_stars_str']
    vegetarian_info = clean_data['vegetarian_info']
    veg_count = clean_data['veg_count']

    who = clean_data['who']
    what = clean_data['what']
    when = clean_data['when']
    where = clean_data['where']
    material = clean_data['material']
    how = clean_data['how']
    why = clean_data['why']
    notes = clean_data['notes']
    additions = clean_data['additions']

    doc_code = f"TP-{datetime.datetime.now().strftime('%Y%m%d')}-001"
    created_date = datetime.datetime.now().strftime('%Y 年 %m 月 %d 日')

    title = f"【{departure_loc}出發 ➔ {countries_str}】{what} {when} 專業企劃書"
    subtitle = f"出發地：{departure_loc} ‧ 交通時程估算：{day_calc['transit_hours']} ‧ {hotel_stars_str} ‧ 完美旅程"

    background_and_goals = {
        "summary": f"本企劃專為【{who}】量身打造，規劃從【{departure_loc}】啟程，預計於【{month_info}】出發，涵蓋【{continent} ➔ {countries_str}】名城 ({cities_str})，入住【{hotel_stars_str}】，照料【{vegetarian_info}】，達成【{why}】之核心目標。",
        "objectives": [
            f"🏛️ **目標一：實際造訪景點之歷史、重要性與到訪價值剖析** — 深度解說【{cities_str}】名勝歷史脈絡與注意事項，非走馬看花。",
            f"🚆 **目標二：由【{departure_loc}】出發之最適交通時程安排** — 預估往返交通花費 {day_calc['transit_hours']}，天數規劃至少 {day_calc['min_days_str']}。",
            f"🏨 **目標三：【{hotel_stars_str}】高品質住宿與【{vegetarian_info}】獨立餐食** — 確保極致舒適體能修復環境與無憂美食。"
        ]
    }

    matrix_5w2h = [
        {"element": "出發地點", "label": "啟程點位", "value": departure_loc},
        {"element": "交通時程預估", "label": "雙向過境時間", "value": day_calc['transit_hours']},
        {"element": "建議最少天數", "label": "天數下限門檻", "value": f"至少需 {day_calc['min_days_str']} (目前規劃: {when})"},
        {"element": "出發月份與季節", "label": "時序規劃", "value": month_info},
        {"element": "造訪國家(自訂/選)", "label": "國家範疇", "value": countries_str},
        {"element": "造訪城市(一二線)", "label": "城市點位", "value": cities_str},
        {"element": "重點景點深度剖析", "label": "歷史/價值/注意事項", "value": "、".join([a['name'] for a in attraction_details])},
        {"element": "住宿星級需求", "label": "飯店規格(勾選)", "value": hotel_stars_str},
        {"element": "特殊飲食需求", "label": "茹素人數/類別", "value": vegetarian_info},
        {"element": "最新入出境與管制", "label": "政策與健康通報", "value": policy_data['entry_visa']},
        {"element": "交通方式", "label": "運具配置", "value": transport_mode},
        {"element": "人 (Who)", "label": "參加對象與規模", "value": who},
        {"element": "事 (What)", "label": "旅遊主題與體驗", "value": what},
        {"element": "時 (When)", "label": "旅遊時間與天數", "value": when},
        {"element": "地 (Where)", "label": "實體景點規劃", "value": where},
        {"element": "物 (Material)", "label": "預算與資源配備", "value": material},
        {"element": "如何 (How)", "label": "行程節奏與餐食風格", "value": how},
        {"element": "為何 (Why)", "label": "企劃目的與效益", "value": why},
        {"element": "特殊事項", "label": "特別需求與備註", "value": f"{notes} {' (補充要求: ' + additions + ')' if additions else ''}"}
    ]

    highlights = [
        {
            "title": f"🏛️ 【{cities_str}】核心景點歷史背景與到訪價值剖析",
            "desc": f"含【{'、'.join([a['name'] for a in attraction_details])}】等名勝之歷史由來、文化重要性與專屬注意事項解說。"
        },
        {
            "title": f"🛂 掌握【{countries_str}】最新邊境與電子通關新制",
            "desc": f"專人協助準備最新入出境申請（如：Visit Japan Web / EES / ETIAS / ESTA / Q-Code），快速無憂通關。"
        },
        {
            "title": f"🚆 從【{departure_loc}】啟程之最適交通與天數規劃",
            "desc": f"經精密估算【{day_calc['transit_hours']}】，規劃至少需 {day_calc['min_days_str']} 的黃金扣除過境遊覽時間。"
        },
        {
            "title": f"🏨 嚴選【{hotel_stars_str}】優質住宿體驗",
            "desc": "入住評價優異之高規格飯店，享受極致舒適設施與早餐。"
        }
    ]

    itinerary_days = build_custom_itinerary(clean_data)

    transport_and_hotel = {
        "transport": [
            f"🚌 **出發與交通配置**：由【{departure_loc}】集合出發，全程採用【{transport_mode}】，配備乘客險與保養合格證照。",
            f"⏱️ **交通時間備忘**：{day_calc['transit_hours']}，團隊均嚴格遵守安全駕駛與過境規範。"
        ],
        "accommodation": [
            f"🛏️ **星級需求(勾選)**：指定入住【{hotel_stars_str}】。",
            "✨ **房型配置**：雙人房（一大床或兩單床），可彈性調整房型。"
        ]
    }

    budget_details = {
        "estimate_summary": f"依據需求【{material}】，本企劃提供透明化且最具性價比之費用結構。",
        "included": [
            f"✅ 從【{departure_loc}】全程往返【{transport_mode}】費用（含過路費、停車費、司機小費與餐宿）",
            f"✅ 每日行程餐食與飲料（包含 {vegetarian_info} 之獨立餐食預訂）",
            "✅ 行程表內所有景點門票、歷史導覽與體驗費用",
            f"✅ 【{hotel_stars_str}】住宿費用（含次日自助早餐）",
            "✅ 觀光署規定之新台幣 500 萬履約責任險 + 20 萬意外醫療險",
            "✅ 隨團專業領隊服務費與團體活動行政費"
        ],
        "excluded": [
            f"❌ 前往【{departure_loc}】集合地點前之個人私人交通支出",
            "❌ 個人專屬護照/簽證辦理費用",
            "❌ 單人房差價（若指定單人入住）"
        ],
        "payment_terms": "訂金為總費用之 30%，尾款於出發前 7 日支付完成。符合旅行業標準定型化契約規範。"
    }

    packing_list = [
        f"📍 **集合與出發**：請於出發當日依指定時間前往【{departure_loc}】集合報到。",
        f"📄 **必備證件與電子認證**：護照 (有效期6個月以上)、申根簽證/電子簽、最新電子通關認證 QR Code。",
        f"🧥 **【{month_info}】穿搭建議**：依據當地氣候，建議採取多層次（洋蔥式）穿搭，準備保暖/防曬外套與雨具。",
        f"🥗 **茹素備忘**：已安排獨立餐食，個人可隨身攜帶喜愛之素食零嘴或習慣醬料。",
        "🔌 **電子產品**：智慧手機、行動電源、充電線與【通用萬用轉接頭】。"
    ]

    risk_management = {
        "weather": "⚡ **氣候與天災備案**：若遇不可抗力天候，隨時啟動順路室內備案景點，保障安全。",
        "medical": "🚑 **醫療與緊急處置**：領隊掌握沿線醫院急診室資訊，並提供 24 小時緊急救援協助。",
        "insurance": "🛡️ **保險雙重保障**：包含旅行業履約責任險與高額旅遊平安險。"
    }

    policy_arrangements = [
        f"🛂 **最新入出境與簽證新措施**：{policy_data['entry_visa']}",
        f"📄 **護照與邊境通關規範**：{policy_data['visa_policy']}",
        f"🏥 **健康與疫情管制措施**：{policy_data['health_control']}",
        f"🛍️ **免稅退稅與海關最新規定**：{policy_data['tax_and_customs']}"
    ]

    special_arrangements = list(policy_arrangements)
    special_arrangements.append(f"📍 **【{departure_loc}】出發交通鏈接**：已針對由【{departure_loc}】往返【{countries_str}】之交通時程進行精算 ({day_calc['transit_hours']})。")
    if veg_count > 0:
        special_arrangements.append(f"🥦 **【{vegetarian_info}】專屬供餐執行標準**：已向行經之所有餐廳預訂專屬素食，獨立裝盤與一般餐食分開。")
    if clean_data.get('notes'):
        special_arrangements.append(f"📝 **飲食與備註處置**：針對【{clean_data['notes']}】，已要求餐廳獨立調製份量供應。")
    if additions:
        special_arrangements.append(f"📝 **增修補充執行**：關於【{additions}】，團隊已將其直接融合納入本次行程中。")
    special_arrangements.append("📞 **專屬 24 小時服務專線**：出發前建立專屬 LINE/WeChat 群組，提供全天候即時諮詢服務。")

    return {
        "doc_code": doc_code,
        "created_date": created_date,
        "title": title,
        "subtitle": subtitle,
        "images": IMAGE_FILES,
        "inputs": raw_data,
        "background_and_goals": background_and_goals,
        "matrix_5w2h": matrix_5w2h,
        "highlights": highlights,
        "attraction_details": attraction_details,
        "itinerary_days": itinerary_days,
        "transport_and_hotel": transport_and_hotel,
        "budget_details": budget_details,
        "packing_list": packing_list,
        "risk_management": risk_management,
        "policy_arrangements": policy_arrangements,
        "special_arrangements": special_arrangements
    }
