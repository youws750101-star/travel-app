# Helper script to make project images self-contained inside static/images
import os
import shutil

SOURCE_FILES = {
    "cover_banner.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_cover_banner_1787833828225.jpg",
    "attraction_highlight.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\attraction_highlight_1787833843216.jpg",
    "hotel_dining.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\hotel_dining_experience_1787833881161.jpg",
    "sticker_passport.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_sticker_passport_1787833980507.jpg",
    "sticker_hotel.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\travel_sticker_hotel_1787833996404.jpg",
    "illustration_itinerary.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\illustration_itinerary_map_1787834117327.jpg",
    "illustration_packing.jpg": r"C:\Users\ygr\.gemini\antigravity\brain\05dff6f5-aab5-43f2-ba87-2240a5f72394\illustration_packing_checklist_1787834133978.jpg"
}

target_dir = os.path.join(os.path.dirname(__file__), 'static', 'images')
os.makedirs(target_dir, exist_ok=True)

for target_name, src_path in SOURCE_FILES.items():
    if os.path.exists(src_path):
        dest_path = os.path.join(target_dir, target_name)
        shutil.copy2(src_path, dest_path)
        print(f"Copied {target_name} to {dest_path}")
