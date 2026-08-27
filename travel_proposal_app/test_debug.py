from generator import generate_proposal

# 測試 1：刻意傳入矛盾資料 (國家選日本，主題卻填花東縱谷，景點填花蓮太魯閣)
test_conflict_data = {
    "continent": "亞洲",
    "country": "日本",
    "region": "關西地區",
    "city": "京都市、大阪市",
    "transport_mode": "國際航班 + 關西專屬巴士",
    "who": "公司同仁 30 人",
    "what": "花東縱谷山海放鬆尊榮之旅",
    "when": "5 天 4 夜",
    "where": "花蓮太魯閣、台東縱谷、瑞穗溫泉",
    "material": "每人 48,000 元",
    "how": "輕鬆慢活",
    "why": "犒賞同仁辛勞",
    "notes": "無"
}

proposal = generate_proposal(test_conflict_data)

print("=== 測試校正結果 ===")
print("標題:", proposal['title'])
print("主題(What):", proposal['inputs']['what'])
print("景點(Where):", proposal['inputs']['where'])
print("第一天行程:", proposal['itinerary_days'][0]['title'])
print("第一天內容:", proposal['itinerary_days'][0]['morning'])
