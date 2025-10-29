from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# --- 1️⃣ Font configuration ---
BASE_DIR = os.path.dirname(__file__)
FONT_DIR = os.path.join(BASE_DIR, "fonts", "dejavu-sans", "ttf")
FONT_PATH = os.path.join(FONT_DIR, "DejaVuSans.ttf")
FONT_NAME = "DejaVuSans"

if not os.path.exists(FONT_PATH):
    raise FileNotFoundError(f"Font not found: {FONT_PATH}")

pdfmetrics.registerFont(TTFont(FONT_NAME, FONT_PATH))

# --- 2️⃣ Output directory ---
OUT_DIR = os.path.join("app", "services", "loan_applications")
os.makedirs(OUT_DIR, exist_ok=True)

# --- 3️⃣ Sample data ---
data = [
    ("loan_accept.pdf", 35000000, 3000000, 10000000, 780, 850, 8),
    ("loan_review.pdf", 20000000, 5000000, 20000000, 650, 600, 4),
    ("loan_decline.pdf", 10000000, 8000000, 25000000, 550, 400, 2),
    ("loan_edge.pdf", 25000000, 2000000, 15000000, 700, 700, 5),
]

# --- 4️⃣ Generate PDFs ---
for filename, income, debt, loan, credit, cic, years in data:
    pdf_path = os.path.join(OUT_DIR, filename)
    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4

    c.setFont(FONT_NAME, 18)
    c.drawCentredString(width / 2, height - 2 * cm, "ĐƠN VAY VỐN CÁ NHÂN")

    c.setFont(FONT_NAME, 12)
    lines = [
        f"Họ tên: Nguyễn Văn B",
        f"Số CMND: 123456789",
        f"Thu nhập hàng tháng: {income:,} VNĐ",
        f"Dư nợ hiện tại: {debt:,} VNĐ",
        f"Số tiền vay: {loan:,} VNĐ",
        f"Điểm tín dụng: {credit}",
        f"CIC: {cic}",
        f"Số năm làm việc: {years} năm",
        "",
        "Tôi xin cam kết rằng các thông tin trên là đúng sự thật.",
    ]

    y = height - 3.5 * cm
    for line in lines:
        c.drawString(2 * cm, y, line)
        y -= 0.8 * cm

    # Chữ ký
    c.line(width - 8 * cm, 3 * cm, width - 2 * cm, 3 * cm)
    c.drawString(width - 7 * cm, 2.5 * cm, "Chữ ký người vay")

    c.showPage()
    c.save()

print(f"✅ Đã tạo {len(data)} hồ sơ PDF Unicode tại: {OUT_DIR}")
