# gộp tất cả json làm 1
import json
from pathlib import Path
from tqdm import tqdm
import os
# Thư mục chứa các file OCR json
ocr_folder = Path("OCR")
# Tập hợp kết quả OCR cuối cùng
final_ocr = {}
# Duyệt qua tất cả các file trong thư mục OCR
for ocr_file in tqdm(sorted(ocr_folder.glob("ocr_all*.json")), desc="Gộp file OCR"):
    print(f"Đang xử lý file: {ocr_file.name}")
    with open(ocr_file, "r", encoding="utf-8") as f:
        ocr_data = json.load(f)
        # Cập nhật vào kết quả cuối cùng
        final_ocr.update(ocr_data)
# Ghi kết quả cuối cùng ra file
output_file = ocr_folder / "ocr_all.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(final_ocr, f, ensure_ascii=False, indent=2)
print(f"\n✅ Hoàn tất gộp OCR. Tổng {len(final_ocr)} mục. Lưu vào: {output_file.resolve()}")
