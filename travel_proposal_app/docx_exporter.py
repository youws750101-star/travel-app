import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def safe_add_picture(doc, img_path, width_inches=6.2, align=WD_ALIGN_PARAGRAPH.CENTER):
    """安全地插入圖片與主題小插圖並設定對齊方式"""
    if img_path and os.path.exists(img_path):
        try:
            p = doc.add_paragraph()
            p.alignment = align
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(10)
            run = p.add_run()
            run.add_picture(img_path, width=Inches(width_inches))
        except Exception as e:
            print(f"插入 Word 圖片失敗 ({img_path}): {e}")

def export_docx(proposal_data: dict, file_path: str):
    """將企劃書資料、高畫質彩圖與全區段亮彩旅遊插畫匯出為 Word (.docx) 檔案"""
    doc = docx.Document()

    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = '微軟正黑體'
    font_normal.size = Pt(11)
    font_normal.color.rgb = RGBColor(0x33, 0x33, 0x33)

    NAVY = RGBColor(0x1E, 0x3A, 0x8A)
    TEAL = RGBColor(0x0D, 0x94, 0x88)
    NAVY_HEX = "1E3A8A"
    LIGHT_BG_HEX = "F3F4F6"
    ACCENT_BG_HEX = "E0F2FE"

    images = proposal_data.get('images', {})

    # ================= 封面 / 頁首標題 =================
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(15)
    title_p.paragraph_format.space_after = Pt(8)
    run_title = title_p.add_run(proposal_data.get('title'))
    run_title.font.size = Pt(20)
    run_title.font.bold = True
    run_title.font.color.rgb = NAVY

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_after = Pt(12)
    run_sub = sub_p.add_run(proposal_data.get('subtitle'))
    run_sub.font.size = Pt(11.5)
    run_sub.font.bold = True
    run_sub.font.color.rgb = TEAL

    # 插入主題高畫質主視覺封面圖片
    if images.get('cover_banner'):
        safe_add_picture(doc, images['cover_banner'], width_inches=6.3)

    # 元數據表格
    meta_table = doc.add_table(rows=2, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    meta_data = [
        [f"企劃編號：{proposal_data.get('doc_code')}", f"提案日期：{proposal_data.get('created_date')}"],
        [f"目標對象：{proposal_data.get('inputs', {}).get('who')}", f"主要目的：{proposal_data.get('inputs', {}).get('why')}"]
    ]

    for r_idx, row in enumerate(meta_table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.width = Inches(3.1)
            set_cell_background(cell, LIGHT_BG_HEX)
            set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(meta_data[r_idx][c_idx])
            run.font.size = Pt(10)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    def add_section_header(title_text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(title_text)
        run.font.size = Pt(13.5)
        run.font.bold = True
        run.font.color.rgb = NAVY
        return p

    # ================= 1. 企劃背景與目標 =================
    add_section_header("一、 企劃背景與目標 (Background & Objectives)")
    bg_data = proposal_data.get('background_and_goals', {})
    
    p_bg = doc.add_paragraph()
    p_bg.paragraph_format.space_after = Pt(6)
    p_bg.paragraph_format.line_spacing = 1.2
    run_bg = p_bg.add_run(bg_data.get('summary'))
    run_bg.font.size = Pt(10.5)

    for obj in bg_data.get('objectives', []):
        p_obj = doc.add_paragraph()
        p_obj.paragraph_format.left_indent = Inches(0.2)
        p_obj.paragraph_format.space_after = Pt(4)
        run_obj = p_obj.add_run(obj.replace('**', ''))
        run_obj.font.size = Pt(10)

    # 插入護照行李特色小插圖
    if images.get('sticker_passport'):
        safe_add_picture(doc, images['sticker_passport'], width_inches=2.0, align=WD_ALIGN_PARAGRAPH.RIGHT)

    # ================= 2. 5W2H 企劃需求彙整對照表 =================
    add_section_header("二、 出發地、景點與 5W2H 需求對照表 (5W2H Matrix)")
    
    matrix_list = proposal_data.get('matrix_5w2h', [])
    matrix_table = doc.add_table(rows=len(matrix_list) + 1, cols=3)
    matrix_table.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers = ["構面 (Element)", "需求項目 (Category)", "具體內容與規劃 (Details)"]
    hdr_cells = matrix_table.rows[0].cells
    for i, h_text in enumerate(headers):
        hdr_cells[i].width = Inches(1.5 if i < 2 else 3.2)
        set_cell_background(hdr_cells[i], NAVY_HEX)
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(h_text)
        run.font.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, item in enumerate(matrix_list):
        row_cells = matrix_table.rows[r_idx + 1].cells
        bg_hex = ACCENT_BG_HEX if r_idx % 2 == 1 else "FFFFFF"
        
        vals = [item['element'], item['label'], item['value']]
        for c_idx, val in enumerate(vals):
            row_cells[c_idx].width = Inches(1.5 if c_idx < 2 else 3.2)
            set_cell_background(row_cells[c_idx], bg_hex)
            set_cell_margins(row_cells[c_idx].cells if hasattr(row_cells[c_idx], 'cells') else row_cells[c_idx], top=100, bottom=100, left=150, right=150)
            p = row_cells[c_idx].paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(9.5)
            if c_idx < 2:
                run.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # ================= 3. 行程亮點與特色 =================
    add_section_header("三、 行程亮點與特色 (Trip Highlights)")
    for hl in proposal_data.get('highlights', []):
        p_hl_title = doc.add_paragraph()
        p_hl_title.paragraph_format.space_before = Pt(6)
        p_hl_title.paragraph_format.space_after = Pt(2)
        run_hl_t = p_hl_title.add_run(hl['title'])
        run_hl_t.font.bold = True
        run_hl_t.font.size = Pt(11)
        run_hl_t.font.color.rgb = TEAL

        p_hl_desc = doc.add_paragraph()
        p_hl_desc.paragraph_format.left_indent = Inches(0.2)
        p_hl_desc.paragraph_format.space_after = Pt(6)
        run_hl_d = p_hl_desc.add_run(hl['desc'])
        run_hl_d.font.size = Pt(10)

    # ================= 4. 景點深度剖析（歷史、重要性、到訪價值與注意事項） =================
    add_section_header("四、 重點造訪景點深度剖析（歷史、重要性、到訪價值與注意事項）")

    # 插入景點特色圖片
    if images.get('attraction_highlight'):
        safe_add_picture(doc, images['attraction_highlight'], width_inches=6.2)

    for att in proposal_data.get('attraction_details', []):
        p_att_name = doc.add_paragraph()
        p_att_name.paragraph_format.space_before = Pt(8)
        p_att_name.paragraph_format.space_after = Pt(2)
        r_att_n = p_att_name.add_run(f"🏛️ {att['name']}")
        r_att_n.font.bold = True
        r_att_n.font.size = Pt(11.5)
        r_att_n.font.color.rgb = NAVY

        att_table = doc.add_table(rows=4, cols=2)
        att_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        att_items = [
            ("📜 歷史背景", att['history']),
            ("🌟 文化重要性", att['significance']),
            ("📸 到訪價值", att['value']),
            ("⚠️ 參觀注意事項", att['precautions'])
        ]

        for r_i, (k, v) in enumerate(att_items):
            r_cells = att_table.rows[r_i].cells
            r_cells[0].width = Inches(1.4)
            r_cells[1].width = Inches(4.8)

            set_cell_background(r_cells[0], "F3F4F6")
            set_cell_background(r_cells[1], "FFFFFF")

            for c in r_cells:
                set_cell_margins(c, top=80, bottom=80, left=120, right=120)

            p_k = r_cells[0].paragraphs[0]
            run_k = p_k.add_run(k)
            run_k.font.bold = True
            run_k.font.size = Pt(9.5)
            run_k.font.color.rgb = RGBColor(0x37, 0x41, 0x51)

            p_v = r_cells[1].paragraphs[0]
            run_v = p_v.add_run(v)
            run_v.font.size = Pt(9.5)

        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ================= 5. 每日詳細行程規劃表 =================
    add_section_header("五、 每日詳細行程規劃 (Detailed Daily Itinerary)")

    # 插入精彩路線地圖旅遊向量插畫
    if images.get('illustration_itinerary'):
        safe_add_picture(doc, images['illustration_itinerary'], width_inches=6.2)

    itinerary_days = proposal_data.get('itinerary_days', [])
    for day in itinerary_days:
        p_day = doc.add_paragraph()
        p_day.paragraph_format.space_before = Pt(10)
        p_day.paragraph_format.space_after = Pt(4)
        run_day = p_day.add_run(day['title'])
        run_day.font.bold = True
        run_day.font.size = Pt(11)
        run_day.font.color.rgb = NAVY

        day_table = doc.add_table(rows=6, cols=2)
        day_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        details = [
            ("🌅 上午行程", day['morning']),
            ("🍱 午餐安排", day['lunch']),
            ("☀️ 下午行程", day['afternoon']),
            ("🍽️ 晚餐安排", day['dinner']),
            ("🏨 住宿飯店", day['hotel']),
            ("💡 溫馨提示", day['notes'])
        ]

        for r_i, (k, v) in enumerate(details):
            r_cells = day_table.rows[r_i].cells
            r_cells[0].width = Inches(1.4)
            r_cells[1].width = Inches(4.8)

            set_cell_background(r_cells[0], LIGHT_BG_HEX)
            set_cell_background(r_cells[1], "FFFFFF")

            for c in r_cells:
                set_cell_margins(c, top=80, bottom=80, left=120, right=120)

            p_k = r_cells[0].paragraphs[0]
            run_k = p_k.add_run(k)
            run_k.font.bold = True
            run_k.font.size = Pt(9.5)
            run_k.font.color.rgb = RGBColor(0x37, 0x41, 0x51)

            p_v = r_cells[1].paragraphs[0]
            run_v = p_v.add_run(v)
            run_v.font.size = Pt(9.5)

        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ================= 6. 交通與住宿資訊 =================
    add_section_header("六、 交通與住宿規劃 (Transport & Accommodation)")

    # 插入飯店與美食主題圖片
    if images.get('hotel_dining'):
        safe_add_picture(doc, images['hotel_dining'], width_inches=6.2)

    t_h = proposal_data.get('transport_and_hotel', {})
    
    p_t_h = doc.add_paragraph()
    p_t_h.add_run("🚌 交通接駁細節：").font.bold = True
    for t_item in t_h.get('transport', []):
        p_t = doc.add_paragraph()
        p_t.paragraph_format.left_indent = Inches(0.2)
        p_t.paragraph_format.space_after = Pt(3)
        p_t.add_run(t_item.replace('**', ''))

    p_a_h = doc.add_paragraph()
    p_a_h.paragraph_format.space_before = Pt(6)
    p_a_h.add_run("🏨 住宿飯店規劃：").font.bold = True
    for a_item in t_h.get('accommodation', []):
        p_a = doc.add_paragraph()
        p_a.paragraph_format.left_indent = Inches(0.2)
        p_a.paragraph_format.space_after = Pt(3)
        p_a.add_run(a_item.replace('**', ''))

    # 插入飯店餐飲五星服務特色小插圖
    if images.get('sticker_hotel'):
        safe_add_picture(doc, images['sticker_hotel'], width_inches=2.0, align=WD_ALIGN_PARAGRAPH.RIGHT)

    # ================= 7. 預算與包含項目明細 =================
    add_section_header("七、 費用預算與包含/不含項目 (Budget & Inclusions)")
    b_details = proposal_data.get('budget_details', {})
    
    p_b_sum = doc.add_paragraph()
    p_b_sum.paragraph_format.space_after = Pt(6)
    p_b_sum.add_run(b_details.get('estimate_summary')).font.size = Pt(10)

    p_inc_hdr = doc.add_paragraph()
    p_inc_hdr.add_run("📌 費用包含項目：").font.bold = True
    for inc in b_details.get('included', []):
        p_inc = doc.add_paragraph()
        p_inc.paragraph_format.left_indent = Inches(0.2)
        p_inc.paragraph_format.space_after = Pt(2)
        p_inc.add_run(inc)

    p_exc_hdr = doc.add_paragraph()
    p_exc_hdr.paragraph_format.space_before = Pt(6)
    p_exc_hdr.add_run("📌 費用不包含項目：").font.bold = True
    for exc in b_details.get('excluded', []):
        p_exc = doc.add_paragraph()
        p_exc.paragraph_format.left_indent = Inches(0.2)
        p_exc.paragraph_format.space_after = Pt(2)
        p_exc.add_run(exc)

    p_pay = doc.add_paragraph()
    p_pay.paragraph_format.space_before = Pt(6)
    p_pay.add_run("💳 付款與退費合約說明：").font.bold = True
    p_pay_desc = doc.add_paragraph()
    p_pay_desc.paragraph_format.left_indent = Inches(0.2)
    p_pay_desc.add_run(b_details.get('payment_terms'))

    # ================= 8. 應備物品與注意事項 =================
    add_section_header("八、 應備物品與攜帶清單 (Packing List & Preparation)")

    # 插入行前準備物品插畫
    if images.get('illustration_packing'):
        safe_add_picture(doc, images['illustration_packing'], width_inches=6.2)

    for item in proposal_data.get('packing_list', []):
        p_pk = doc.add_paragraph()
        p_pk.paragraph_format.left_indent = Inches(0.2)
        p_pk.paragraph_format.space_after = Pt(3)
        p_pk.add_run(item.replace('**', ''))

    # ================= 9. 最新入出境規定與健康管制 =================
    add_section_header("九、 最新入出境規定、旅遊新措施與健康/疫情管制通報 (Policy & Health Regulations)")
    for pol in proposal_data.get('policy_arrangements', []):
        p_pol = doc.add_paragraph()
        p_pol.paragraph_format.left_indent = Inches(0.2)
        p_pol.paragraph_format.space_after = Pt(4)
        p_pol.add_run(pol.replace('**', ''))

    # ================= 10. 風險管理與特殊事項處置 =================
    add_section_header("十、 風險管理與特殊事項處置 (Risk Management & Special Notes)")
    rm = proposal_data.get('risk_management', {})
    for rm_k in ['weather', 'medical', 'insurance']:
        if rm_k in rm:
            p_rm = doc.add_paragraph()
            p_rm.paragraph_format.left_indent = Inches(0.2)
            p_rm.paragraph_format.space_after = Pt(4)
            p_rm.add_run(rm[rm_k].replace('**', ''))

    for sp in proposal_data.get('special_arrangements', []):
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.left_indent = Inches(0.2)
        p_sp.paragraph_format.space_after = Pt(4)
        p_sp.add_run(sp.replace('**', ''))

    doc.save(file_path)
    return file_path
