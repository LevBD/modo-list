from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Register DejaVu fonts (support Cyrillic + Ukrainian)
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

# Colors
COLOR_ACCENT = HexColor("#2563EB")     # Blue accent
COLOR_DARK   = HexColor("#1E293B")     # Dark text
COLOR_MID    = HexColor("#475569")     # Secondary text
COLOR_LIGHT  = HexColor("#F1F5F9")     # Section bg
COLOR_LINE   = HexColor("#CBD5E1")     # Divider

# Styles
def styles():
    name_style = ParagraphStyle("Name",
        fontName="DejaVu-Bold", fontSize=22, textColor=COLOR_DARK, leading=28, spaceAfter=2)

    title_style = ParagraphStyle("Title",
        fontName="DejaVu", fontSize=13, textColor=COLOR_ACCENT, leading=18, spaceAfter=4)

    contact_style = ParagraphStyle("Contact",
        fontName="DejaVu", fontSize=9, textColor=COLOR_MID, leading=14, spaceAfter=0)

    section_style = ParagraphStyle("Section",
        fontName="DejaVu-Bold", fontSize=11, textColor=COLOR_ACCENT, leading=16,
        spaceBefore=14, spaceAfter=4)

    body_style = ParagraphStyle("Body",
        fontName="DejaVu", fontSize=9.5, textColor=COLOR_DARK, leading=15, spaceAfter=3)

    bullet_style = ParagraphStyle("Bullet",
        fontName="DejaVu", fontSize=9.5, textColor=COLOR_DARK,
        leading=15, leftIndent=12, spaceAfter=2)

    job_title_style = ParagraphStyle("JobTitle",
        fontName="DejaVu-Bold", fontSize=10.5, textColor=COLOR_DARK,
        leading=15, spaceBefore=8, spaceAfter=1)

    job_period_style = ParagraphStyle("Period",
        fontName="DejaVu", fontSize=9, textColor=COLOR_MID, leading=13, spaceAfter=4)

    return {
        "name": name_style,
        "title": title_style,
        "contact": contact_style,
        "section": section_style,
        "body": body_style,
        "bullet": bullet_style,
        "job_title": job_title_style,
        "job_period": job_period_style,
    }

def divider():
    return HRFlowable(width="100%", thickness=0.5, color=COLOR_LINE, spaceAfter=6, spaceBefore=2)

def section_header(text, s):
    return [
        Paragraph(text.upper(), s["section"]),
        divider(),
    ]

def bullet(text, s):
    return Paragraph(f"\u2022\u2002{text}", s["bullet"])

def build_pdf(output_path):
    s = styles()
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18*mm,
        rightMargin=18*mm,
        topMargin=14*mm,
        bottomMargin=14*mm,
    )

    story = []

    # ── HEADER ──────────────────────────────────────────────────────────────
    story.append(Paragraph("Левіщев Богдан Дем'янович", s["name"]))
    story.append(Paragraph("Frontend-розробник (Angular)", s["title"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "📍 Київ, Україна   |   "
        "📧 bogdanlevishchev@gmail.com   |   "
        '🔗 <a href="https://www.linkedin.com/in/bogdanlevishchev/" color="#2563EB">LinkedIn</a>',
        s["contact"]
    ))
    story.append(Spacer(1, 10))
    story.append(divider())

    # ── PRO MENE ────────────────────────────────────────────────────────────
    story += section_header("Про мене", s)
    story.append(Paragraph(
        "Frontend-розробник з 5+ роками комерційного досвіду на Angular (15–20), TypeScript 5+. "
        "Спеціалізуюсь на розробці масштабованих CRM-рішень у B2B/B2C сегментах (телеком): "
        "компонентна архітектура, Reactive Forms з кастомними валідаторами, управління асинхронністю через RxJS. "
        "Досвід інтеграції з REST API: retry-логіка, нормалізація відповідей, централізація запитів. "
        "Знайомий з Angular Signals (signal, computed, toSignal), активно вивчаю підхід у рамках переходу на Angular 20+. "
        "Регулярно рефакторю legacy-код та оптимізую продуктивність (OnPush, lazy loading). "
        "Відкритий до роботи з real-time інтеграціями та платіжними флоу.",
        s["body"]
    ))

    # ── HARD SKILLS ──────────────────────────────────────────────────────────
    story += section_header("Hard Skills", s)

    skills = [
        ("Core",         "Angular 15–20 (standalone components, Signals, modern template syntax), TypeScript 5+, JavaScript (ES6+)"),
        ("Реактивність", "RxJS (operators, subjects, takeUntilDestroyed)"),
        ("UI",           "Angular Material, HTML5, SCSS (BEM)"),
        ("Форми",        "Reactive Forms, custom validators"),
        ("Інтеграції",   "REST API, ngx-translate (i18n)"),
        ("Інструменти",  "Git (Git Flow, code review)"),
    ]

    for label, value in skills:
        row_data = [[
            Paragraph(f"<b>{label}:</b>", s["body"]),
            Paragraph(value, s["body"]),
        ]]
        tbl = Table(row_data, colWidths=[38*mm, 130*mm])
        tbl.setStyle(TableStyle([
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 0),
            ("RIGHTPADDING", (0,0), (-1,-1), 0),
            ("TOPPADDING", (0,0), (-1,-1), 1),
            ("BOTTOMPADDING", (0,0), (-1,-1), 1),
        ]))
        story.append(tbl)

    # ── DOSVID ───────────────────────────────────────────────────────────────
    story += section_header("Досвід роботи", s)

    # — ITSmartFlex —
    story.append(Paragraph("ITSmartFlex — Frontend-розробник (Angular)", s["job_title"]))
    story.append(Paragraph("14.04.2022 – теперішній час   |   CRM для бізнесів у сфері телеком", s["job_period"]))

    it_bullets = [
        "Розробка нового функціоналу та підтримка/рефакторинг існуючого в CRM для телеком-бізнесів.",
        "Розробка UI-модулів для B2B і B2C сегментів, reusable-компоненти для використання в різних частинах продукту.",
        "Інтеграція з REST API: проектування запитів, обробка помилок і retry-логіка через RxJS-оператори, нормалізація відповідей.",
        "Централізував API-логіку на рівні root-сервісів, усунув дублювання викликів у feature-модулях — скоротив кількість надлишкових запитів.",
        "Реалізував кастомний валідатор для перевірки контрольної суми номеру SIM-карти за алгоритмом Luhn (Reactive Forms).",
        "Рефакторинг legacy-коду: спрощення структури модулів, покращення читабельності та підтримуваності.",
        "Оптимізація продуктивності: OnPush change detection, trackBy, lazy loading модулів.",
        "Командна робота: узгодження API з backend, робота з макетами дизайнерів, уточнення вимог з BA; Git Flow, code review, Agile/Scrum.",
    ]
    for b in it_bullets:
        story.append(bullet(b, s))

    story.append(Spacer(1, 8))

    # — Ucode —
    story.append(Paragraph("Ucode IT Academy — Frontend-розробник (Angular)", s["job_title"]))
    story.append(Paragraph("01.01.2021 – 31.03.2022   |   LMS, CRM у сфері EduTech", s["job_period"]))

    ucode_bullets = [
        "Розробка Angular-застосунків (LMS, CRM): компонентна архітектура, REST API, RxJS, Reactive Forms, адаптивна верстка.",
        "Командна робота в Agile/Scrum: Git Flow, code review, виконання задач по спринтах.",
    ]
    for b in ucode_bullets:
        story.append(bullet(b, s))

    # ── ДОДАТКОВА ІНФОРМАЦІЯ ─────────────────────────────────────────────────
    story += section_header("Додаткова інформація", s)

    extra = [
        ("Англійська",       "Pre-Intermediate (A2–B1) — читання технічної документації"),
        ("Формат роботи",    "Remote / Hybrid / Office — за домовленістю"),
    ]
    for label, value in extra:
        row_data = [[
            Paragraph(f"<b>{label}:</b>", s["body"]),
            Paragraph(value, s["body"]),
        ]]
        tbl = Table(row_data, colWidths=[38*mm, 130*mm])
        tbl.setStyle(TableStyle([
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 0),
            ("RIGHTPADDING", (0,0), (-1,-1), 0),
            ("TOPPADDING", (0,0), (-1,-1), 1),
            ("BOTTOMPADDING", (0,0), (-1,-1), 1),
        ]))
        story.append(tbl)

    doc.build(story)
    print(f"PDF created: {output_path}")


if __name__ == "__main__":
    build_pdf("/workspace/Levishchev_Bogdan_Resume.pdf")
