import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable, Image
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def register_chinese_font():
    font_candidates = [
        ("C:\\Windows\\Fonts\\msjh.ttc", 0, "MSJH"),
        ("C:\\Windows\\Fonts\\msjh.ttf", None, "MSJH"),
        ("C:\\Windows\\Fonts\\simhei.ttf", None, "MSJH"),
        ("C:\\Windows\\Fonts\\kaiu.ttf", None, "MSJH"),
        ("C:\\Windows\\Fonts\\mingliu.ttc", 0, "MSJH"),
    ]

    for font_path, sub_idx, font_name in font_candidates:
        if os.path.exists(font_path):
            try:
                if sub_idx is not None:
                    pdfmetrics.registerFont(TTFont(font_name, font_path, subfontIndex=sub_idx))
                else:
                    pdfmetrics.registerFont(TTFont(font_name, font_path))
                return font_name
            except Exception as e:
                print(f"嘗試載入字型 {font_path} 失敗: {e}")
                continue
    
    return "Helvetica"

def safe_add_pdf_image(story, img_path, target_width=520, target_height=None):
    """安全加入高畫質圖片與插畫至 PDF 流"""
    if img_path and os.path.exists(img_path):
        try:
            if target_height is None:
                target_height = int(target_width * 9 / 16)
            story.append(Spacer(1, 4))
            story.append(Image(img_path, width=target_width, height=target_height))
            story.append(Spacer(1, 8))
        except Exception as e:
            print(f"插圖片至 PDF 失敗 ({img_path}): {e}")

def export_pdf(proposal_data: dict, file_path: str):
    """將企劃書資料、高畫質彩圖與主題特色插圖匯出為 PDF (.pdf) 檔案"""
    font_name = register_chinese_font()

    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    story = []
    styles = getSampleStyleSheet()

    style_title = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=17,
        leading=21,
        textColor=colors.HexColor('#1E3A8A'),
        alignment=1,
        spaceAfter=6
    )

    style_subtitle = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#0D9488'),
        alignment=1,
        spaceAfter=10
    )

    style_heading = ParagraphStyle(
        'SecHeading',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=11.5,
        leading=15,
        textColor=colors.HexColor('#1E3A8A'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    style_subheading = ParagraphStyle(
        'SecSubHeading',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=10,
        leading=13,
        textColor=colors.HexColor('#0D9488'),
        spaceBefore=5,
        spaceAfter=3,
        keepWithNext=True
    )

    style_body = ParagraphStyle(
        'BodyTextCN',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#222222'),
        spaceAfter=3
    )

    style_table_hdr = ParagraphStyle(
        'TableHdr',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=0
    )

    style_table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName=font_name,
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#333333')
    )

    images = proposal_data.get('images', {})

    # 1. 封面與標題
    title_clean = proposal_data.get('title', '').replace('**', '')
    sub_clean = proposal_data.get('subtitle', '').replace('**', '')
    story.append(Paragraph(title_clean, style_title))
    story.append(Paragraph(sub_clean, style_subtitle))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#1E3A8A'), spaceAfter=8))

    # 插入主題封面高畫質圖片
    if images.get('cover_banner'):
        safe_add_pdf_image(story, images['cover_banner'], target_width=520)

    meta_table_data = [
        [
            Paragraph(f"<b>企劃編號：</b>{proposal_data.get('doc_code')}", style_body),
            Paragraph(f"<b>提案日期：</b>{proposal_data.get('created_date')}", style_body)
        ],
        [
            Paragraph(f"<b>目標對象：</b>{proposal_data.get('inputs', {}).get('who')}", style_body),
            Paragraph(f"<b>企劃目的：</b>{proposal_data.get('inputs', {}).get('why')}", style_body)
        ]
    ]

    t_meta = Table(meta_table_data, colWidths=[260, 260])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F3F4F6')),
        ('PADDING', (0, 0), (-1, -1), 4),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LINEBELOW', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E7EB')),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 6))

    # 2. 企劃背景與目標
    story.append(Paragraph("一、 企劃背景與目標 (Background & Objectives)", style_heading))
    bg_data = proposal_data.get('background_and_goals', {})
    story.append(Paragraph(bg_data.get('summary', '').replace('**', ''), style_body))
    for obj in bg_data.get('objectives', []):
        story.append(Paragraph(obj.replace('**', ''), style_body))

    # 插入護照行李旅遊主題小插圖
    if images.get('sticker_passport'):
        safe_add_pdf_image(story, images['sticker_passport'], target_width=130, target_height=130)

    # 3. 5W2H 企劃需求彙整對照表
    story.append(Paragraph("二、 出發地、景點與 5W2H 需求對照表 (5W2H Matrix)", style_heading))
    matrix_list = proposal_data.get('matrix_5w2h', [])
    
    matrix_table_data = [[
        Paragraph("<b>構面</b>", style_table_hdr),
        Paragraph("<b>需求項目</b>", style_table_hdr),
        Paragraph("<b>具體內容與規劃</b>", style_table_hdr)
    ]]

    for item in matrix_list:
        matrix_table_data.append([
            Paragraph(f"<b>{item['element']}</b>", style_table_cell),
            Paragraph(f"<b>{item['label']}</b>", style_table_cell),
            Paragraph(item['value'], style_table_cell)
        ])

    t_matrix = Table(matrix_table_data, colWidths=[90, 110, 320])
    t_matrix.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('PADDING', (0, 0), (-1, -1), 3.5),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
    ]))
    story.append(t_matrix)
    story.append(Spacer(1, 6))

    # 4. 行程亮點
    story.append(Paragraph("三、 行程亮點與特色 (Trip Highlights)", style_heading))
    for hl in proposal_data.get('highlights', []):
        story.append(Paragraph(hl['title'].replace('**', ''), style_subheading))
        story.append(Paragraph(hl['desc'].replace('**', ''), style_body))

    # 5. 景點深度剖析（歷史、重要性、到訪價值與注意事項）
    story.append(Paragraph("四、 重點造訪景點深度剖析 (Attractions Analysis)", style_heading))
    
    # 插入景點與名勝主題圖片
    if images.get('attraction_highlight'):
        safe_add_pdf_image(story, images['attraction_highlight'], target_width=520)

    for att in proposal_data.get('attraction_details', []):
        story.append(Paragraph(f"🏛️ {att['name']}", style_subheading))
        
        att_t_data = [
            [Paragraph("<b>📜 歷史背景</b>", style_table_cell), Paragraph(att['history'], style_table_cell)],
            [Paragraph("<b>🌟 文化重要性</b>", style_table_cell), Paragraph(att['significance'], style_table_cell)],
            [Paragraph("<b>📸 到訪價值</b>", style_table_cell), Paragraph(att['value'], style_table_cell)],
            [Paragraph("<b>⚠️ 參觀注意事項</b>", style_table_cell), Paragraph(att['precautions'], style_table_cell)],
        ]
        
        t_att = Table(att_t_data, colWidths=[80, 440])
        t_att.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F1F5F9')),
            ('PADDING', (0, 0), (-1, -1), 3),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ]))
        story.append(t_att)
        story.append(Spacer(1, 4))

    # 6. 每日詳細行程
    story.append(Paragraph("五、 每日詳細行程規劃 (Detailed Daily Itinerary)", style_heading))

    # 插入旅遊路線地圖向量插畫
    if images.get('illustration_itinerary'):
        safe_add_pdf_image(story, images['illustration_itinerary'], target_width=520)

    itinerary_days = proposal_data.get('itinerary_days', [])
    for day in itinerary_days:
        story.append(Paragraph(day['title'], style_subheading))
        
        day_t_data = [
            [Paragraph("<b>🌅 上午</b>", style_table_cell), Paragraph(day['morning'], style_table_cell)],
            [Paragraph("<b>🍱 午餐</b>", style_table_cell), Paragraph(day['lunch'], style_table_cell)],
            [Paragraph("<b>☀️ 下午</b>", style_table_cell), Paragraph(day['afternoon'], style_table_cell)],
            [Paragraph("<b>🍽️ 晚餐</b>", style_table_cell), Paragraph(day['dinner'], style_table_cell)],
            [Paragraph("<b>🏨 住宿</b>", style_table_cell), Paragraph(day['hotel'], style_table_cell)],
            [Paragraph("<b>💡 提示</b>", style_table_cell), Paragraph(day['notes'], style_table_cell)],
        ]
        
        t_day = Table(day_t_data, colWidths=[65, 455])
        t_day.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F1F5F9')),
            ('PADDING', (0, 0), (-1, -1), 3),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ]))
        story.append(t_day)
        story.append(Spacer(1, 4))

    # 7. 交通與住宿
    story.append(Paragraph("六、 交通與住宿規劃 (Transport & Accommodation)", style_heading))

    # 插入度假飯店與美食主題圖片
    if images.get('hotel_dining'):
        safe_add_pdf_image(story, images['hotel_dining'], target_width=520)

    t_h = proposal_data.get('transport_and_hotel', {})
    story.append(Paragraph("<b>🚌 交通運具與安全規畫：</b>", style_body))
    for t_item in t_h.get('transport', []):
        story.append(Paragraph(t_item.replace('**', ''), style_body))
    story.append(Paragraph("<b>🏨 飯店與星級規格：</b>", style_body))
    for a_item in t_h.get('accommodation', []):
        story.append(Paragraph(a_item.replace('**', ''), style_body))

    # 插入飯店與餐飲五星服務主題小插圖
    if images.get('sticker_hotel'):
        safe_add_pdf_image(story, images['sticker_hotel'], target_width=130, target_height=130)

    # 8. 費用與包含/不含項目
    story.append(Paragraph("七、 費用預算與包含/不含項目 (Budget & Inclusions)", style_heading))
    b_details = proposal_data.get('budget_details', {})
    story.append(Paragraph(b_details.get('estimate_summary', ''), style_body))
    story.append(Paragraph("<b>✅ 費用包含：</b>", style_body))
    for inc in b_details.get('included', []):
        story.append(Paragraph(inc, style_body))
    story.append(Paragraph("<b>❌ 費用不含：</b>", style_body))
    for exc in b_details.get('excluded', []):
        story.append(Paragraph(exc, style_body))
    story.append(Paragraph(f"<b>💳 付款條款：</b>{b_details.get('payment_terms', '')}", style_body))

    # 9. 應備物品
    story.append(Paragraph("八、 應備物品與攜帶清單 (Packing List)", style_heading))

    # 插入行前裝備小插圖
    if images.get('illustration_packing'):
        safe_add_pdf_image(story, images['illustration_packing'], target_width=520)

    for item in proposal_data.get('packing_list', []):
        story.append(Paragraph(item.replace('**', ''), style_body))

    # 10. 最新入出境規定與健康管制
    story.append(Paragraph("九、 最新入出境規定、旅遊新措施與健康/疫情管制通報 (Policy & Health Regulations)", style_heading))
    for pol in proposal_data.get('policy_arrangements', []):
        story.append(Paragraph(pol.replace('**', ''), style_body))

    # 11. 風險管理與特殊處置
    story.append(Paragraph("十、 風險管理與特殊事項處置 (Risk & Special Notes)", style_heading))
    rm = proposal_data.get('risk_management', {})
    for rm_k in ['weather', 'medical', 'insurance']:
        if rm_k in rm:
            story.append(Paragraph(rm[rm_k].replace('**', ''), style_body))

    for sp in proposal_data.get('special_arrangements', []):
        story.append(Paragraph(sp.replace('**', ''), style_body))

    doc.build(story)
    return file_path
