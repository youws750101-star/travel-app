import os
import zipfile

source_dir = r"C:\Users\ygr\.gemini\antigravity\scratch\travel_proposal_app"
zip_path = r"C:\Users\ygr\.gemini\antigravity\scratch\travel_proposal_app.zip"

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.pyc') or '__pycache__' in root or '.git' in root or file == 'travel_proposal_app.zip':
                continue
            abs_path = os.path.join(root, file)
            rel_path = os.path.relpath(abs_path, source_dir)
            zipf.write(abs_path, rel_path)

print(f"Zip created at: {zip_path}")
