import os
import json
import traceback
from flask import Flask, render_template, request, jsonify, send_file
from generator import generate_proposal
from docx_exporter import export_docx
from pdf_exporter import export_pdf

app = Flask(__name__)
BASE_DIR = os.path.dirname(__file__)
EXPORT_DIR = os.path.join(BASE_DIR, 'exports')
os.makedirs(EXPORT_DIR, exist_ok=True)

STATIC_IMG_DIR = os.path.join(BASE_DIR, 'static', 'images')
os.makedirs(STATIC_IMG_DIR, exist_ok=True)

IMAGE_PATHS = {
    "cover_banner": os.path.join(STATIC_IMG_DIR, "cover_banner.jpg"),
    "attraction_highlight": os.path.join(STATIC_IMG_DIR, "attraction_highlight.jpg"),
    "hotel_dining": os.path.join(STATIC_IMG_DIR, "hotel_dining.jpg"),
    "sticker_passport": os.path.join(STATIC_IMG_DIR, "sticker_passport.jpg"),
    "sticker_hotel": os.path.join(STATIC_IMG_DIR, "sticker_hotel.jpg"),
    "illustration_itinerary": os.path.join(STATIC_IMG_DIR, "illustration_itinerary.jpg"),
    "illustration_packing": os.path.join(STATIC_IMG_DIR, "illustration_packing.jpg")
}

FALLBACK_BRAIN_PATHS = {
    "cover_banner": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_cover_banner_1787833828225.jpg",
    "attraction_highlight": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\attraction_highlight_1787833843216.jpg",
    "hotel_dining": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\hotel_dining_experience_1787833881161.jpg",
    "sticker_passport": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_sticker_passport_1787833980507.jpg",
    "sticker_hotel": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_sticker_hotel_1787833996404.jpg",
    "illustration_itinerary": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\illustration_itinerary_map_1787834117327.jpg",
    "illustration_packing": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\illustration_packing_checklist_1787834133978.jpg"
}

@app.route('/')
def index():
    """首頁：渲染企劃書生成精靈 Web 介面 (支援 Koyeb 雲端部署)"""
    return render_template('index.html')

@app.route('/api/image/<img_name>')
def get_image(img_name):
    """回傳旅遊主題高畫質亮麗圖片與多款特色插圖 (支援相對路徑與備份)"""
    path = IMAGE_PATHS.get(img_name)
    if path and os.path.exists(path):
        return send_file(path, mimetype='image/jpeg')
    
    fallback = FALLBACK_BRAIN_PATHS.get(img_name)
    if fallback and os.path.exists(fallback):
        return send_file(fallback, mimetype='image/jpeg')

    return "Image not found", 404

@app.route('/api/summarize', methods=['POST'])
def api_summarize():
    try:
        data = request.json or {}
        summary = {
            "continent": data.get('continent', '亞洲'),
            "country": data.get('country', '台灣'),
            "region": data.get('region', '花東縱谷'),
            "city": data.get('city', '花蓮/台東'),
            "transport_mode": data.get('transport_mode', '專屬豪華大巴 + 火車'),
            "who": data.get('who', '未提供 (預設：公司團隊/家族成員)'),
            "what": data.get('what', '未提供 (預設：主題特色體驗)'),
            "when": data.get('when', '未提供 (預設：3天2夜)'),
            "where": data.get('where', '未提供 (預設：熱門風景區)'),
            "material": data.get('material', '未提供 (預設：適中預算與豪華交通)'),
            "how": data.get('how', '未提供 (預設：步調放鬆與風味料理)'),
            "why": data.get('why', '未提供 (預設：放鬆身心與團隊凝聚)'),
            "notes": data.get('notes', '無特別事項')
        }
        return jsonify({
            "status": "success",
            "message": "地理篩選與 5W2H 摘要整理完成，請確認是否有需要增修之處",
            "summary": summary
        })
    except Exception as e:
        traceback.print_exc()
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/generate', methods=['POST'])
def api_generate():
    try:
        data = request.json or {}
        proposal = generate_proposal(data)
        return jsonify({
            "status": "success",
            "proposal": proposal
        })
    except Exception as e:
        print("❌ 企劃書生成錯誤:")
        traceback.print_exc()
        return jsonify({"status": "error", "message": f"企劃書生成失敗: {str(e)}"}), 500

@app.route('/api/export/docx', methods=['POST'])
def api_export_docx():
    try:
        data = request.json or {}
        proposal = generate_proposal(data)
        
        file_name = f"Travel_Proposal_{proposal['doc_code']}.docx"
        file_path = os.path.join(EXPORT_DIR, file_name)
        
        export_docx(proposal, file_path)
        return send_file(file_path, as_attachment=True, download_name=file_name)
    except Exception as e:
        print("❌ Word 匯出錯誤:")
        traceback.print_exc()
        return jsonify({"status": "error", "message": f"Word 匯出失敗: {str(e)}"}), 500

@app.route('/api/export/pdf', methods=['POST'])
def api_export_pdf():
    try:
        data = request.json or {}
        proposal = generate_proposal(data)
        
        file_name = f"Travel_Proposal_{proposal['doc_code']}.pdf"
        file_path = os.path.join(EXPORT_DIR, file_name)
        
        export_pdf(proposal, file_path)
        return send_file(file_path, as_attachment=True, download_name=file_name)
    except Exception as e:
        print("❌ PDF 匯出錯誤:")
        traceback.print_exc()
        return jsonify({"status": "error", "message": f"PDF 匯出失敗: {str(e)}"}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 專業旅遊企劃書生成 APP 啟動中 (Port: {port})...")
    app.run(host='0.0.0.0', port=port, debug=True)
