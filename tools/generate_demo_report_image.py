from PIL import Image, ImageDraw, ImageFont

def load_font(size: int):
    # Windows Arial path (most common)
    paths = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

def main():
    W, H = 2480, 3508  # A4-ish @ 300dpi -> much better OCR
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    font_title = load_font(48)
    font = load_font(34)
    font_small = load_font(30)

    y = 80
    d.text((80, y), "DEMO DIAGNOSTIC LAB - BLOOD REPORT", fill="black", font=font_title)
    y += 90
    d.text((80, y), "Patient: Demo User", fill="black", font=font)
    d.text((900, y), "Age/Sex: 24/M", fill="black", font=font)
    d.text((1500, y), "Date: 15 Aug 2026", fill="black", font=font)  # avoids 2026-08-15 pattern
    y += 90

    # Table header
    d.rectangle([80, y, W-80, y+70], outline="black", width=4)
    d.text((110, y+18), "Test", fill="black", font=font)
    d.text((1100, y+18), "Value", fill="black", font=font)
    d.text((1400, y+18), "Unit", fill="black", font=font)
    d.text((1700, y+18), "Reference Range", fill="black", font=font)
    y += 80

    rows = [
        ("Hemoglobin", "10.8", "g/dL", "13.0 - 17.0"),
        ("Vitamin D (25-OH)", "14", "ng/mL", "30 - 100"),
        ("Vitamin B12", "180", "pg/mL", "200 - 900"),
        ("Total Cholesterol", "212", "mg/dL", "0 - 200"),
        ("LDL Cholesterol", "142", "mg/dL", "0 - 100"),
        ("HDL Cholesterol", "38", "mg/dL", "40 - 60"),
        ("Triglycerides", "178", "mg/dL", "0 - 150"),
        ("TSH", "6.2", "uIU/mL", "0.4 - 4.5"),
        ("Fasting Glucose", "108", "mg/dL", "70 - 99"),
    ]

    row_h = 72
    for test, val, unit, rr in rows:
        d.rectangle([80, y, W-80, y+row_h], outline="black", width=2)
        d.text((110, y+18), test, fill="black", font=font_small)
        d.text((1120, y+18), val, fill="black", font=font_small)
        d.text((1400, y+18), unit, fill="black", font=font_small)
        d.text((1700, y+18), rr, fill="black", font=font_small)
        y += row_h + 8

    out = "demo_report.png"
    img.save(out)
    print(f"Saved: {out}")

if __name__ == "__main__":
    main()