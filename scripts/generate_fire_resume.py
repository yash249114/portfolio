"""Generate the dark Souls-inspired resume PDF from the verified portfolio resume."""

from pathlib import Path
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public" / "downloads" / "Yashwanth_Raj_Mouli_Resume_Royal_Gold.pdf"
BG = colors.HexColor("#100d0b")
PANEL = colors.HexColor("#18130f")
GOLD = colors.HexColor("#c8a86b")
EMBER = colors.HexColor("#e36c35")
INK = colors.HexColor("#eee4d4")
BODY = colors.HexColor("#d6c9b6")
MUTED = colors.HexColor("#b6a994")


def register_fonts():
    candidates = [
        (r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\georgiab.ttf"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"),
    ]
    for regular, bold in candidates:
        if os.path.exists(regular) and os.path.exists(bold):
            pdfmetrics.registerFont(TTFont("ResumeSerif", regular))
            pdfmetrics.registerFont(TTFont("ResumeSerifBold", bold))
            break
    else:
        pdfmetrics.registerFontFamily("Helvetica", normal="Helvetica", bold="Helvetica-Bold", italic="Helvetica-Oblique")
        return "Helvetica", "Helvetica-Bold", "Helvetica-Oblique"
    return "ResumeSerif", "ResumeSerifBold", "ResumeSerif"


SERIF, SERIF_BOLD, SERIF_ITALIC = register_fonts()
SANS = "Helvetica"
SANS_BOLD = "Helvetica-Bold"
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="Name", fontName=SERIF, fontSize=22, leading=25, textColor=INK,
    alignment=TA_CENTER, spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="Contact", fontName=SANS, fontSize=8.2, leading=11, textColor=MUTED,
    alignment=TA_CENTER, spaceAfter=1,
))
styles.add(ParagraphStyle(
    name="Position", fontName=SANS_BOLD, fontSize=8.6, leading=12, textColor=GOLD,
    alignment=TA_CENTER, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="Section", fontName=SANS_BOLD, fontSize=9.2, leading=11,
    textColor=GOLD, spaceBefore=6, spaceAfter=4, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="Body", fontName=SANS, fontSize=8.35, leading=11.2, textColor=BODY,
    alignment=TA_LEFT, spaceAfter=2,
))
styles.add(ParagraphStyle(
    name="Entry", fontName=SANS_BOLD, fontSize=8.55, leading=10.5,
    textColor=INK, spaceBefore=2, spaceAfter=1, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="Sub", fontName=SANS, fontSize=7.8, leading=9.5,
    textColor=MUTED, spaceAfter=1, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="ResumeBullet", fontName=SANS, fontSize=8.05, leading=10.5,
    textColor=BODY, leftIndent=10, firstLineIndent=-7, bulletIndent=0, spaceAfter=1,
))
styles.add(ParagraphStyle(
    name="Skills", fontName=SANS, fontSize=7.95, leading=10.1,
    textColor=BODY, spaceAfter=1,
))


def paragraph(text, style):
    return Paragraph(text, styles[style])


def section(title):
    return [Spacer(1, 3), paragraph(title.upper(), "Section"), HRFlowable(
        width="100%", thickness=0.45, color=colors.Color(GOLD.red, GOLD.green, GOLD.blue, alpha=0.48),
        spaceBefore=0, spaceAfter=4,
    )]


def bullet(text):
    return paragraph(f"<font color='#e36c35'>•</font> {text}", "ResumeBullet")


def project(title, dates, stack, repo, live, points):
    link = (
        f"<link href='{repo}' color='#dfbd7e'>[GitHub]</link>"
        f"&nbsp;&nbsp; <link href='{live}' color='#dfbd7e'>[Live]</link>"
    )
    items = [
        paragraph(f"{title}<font name='{SANS}' size='7.6' color='#b6a994'>  {dates}</font>", "Entry"),
        paragraph(f"<i>{stack}</i> &nbsp; {link}", "Sub"),
    ]
    items.extend(bullet(point) for point in points)
    return KeepTogether(items)


def page_chrome(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(BG)
    canvas.rect(0, 0, width, height, stroke=0, fill=1)
    canvas.setFillColor(PANEL)
    canvas.roundRect(22, 22, width - 44, height - 44, 5, stroke=0, fill=1)
    canvas.setStrokeColor(colors.Color(GOLD.red, GOLD.green, GOLD.blue, alpha=0.72))
    canvas.setLineWidth(0.65)
    canvas.roundRect(25, 25, width - 50, height - 50, 4, stroke=1, fill=0)
    canvas.setStrokeColor(EMBER)
    canvas.setLineWidth(1.5)
    canvas.line(46, height - 28, width - 46, height - 28)
    canvas.setFillColor(MUTED)
    canvas.setFont(SANS, 7)
    canvas.drawString(42, 32, "SANA YASWANTH RAJ MOULI  ·  SOFTWARE ENGINEER")
    canvas.drawRightString(width - 42, 32, f"{doc.page}")
    canvas.restoreState()


def build():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4,
        rightMargin=39, leftMargin=39, topMargin=41, bottomMargin=44,
        title="Sana Yaswanth Raj Mouli - Resume",
        author="Sana Yaswanth Raj Mouli",
        subject="Software Engineer Resume",
    )
    story = [
        paragraph("SANA YASWANTH RAJ MOULI", "Name"),
        paragraph("Kakinada, India  ·  Open to Relocate  ·  <link href='tel:+916304464177' color='#b6a994'>+91 6304464177</link>", "Contact"),
        paragraph("<link href='mailto:yaswanthrajmouli14@gmail.com' color='#dfbd7e'>yaswanthrajmouli14@gmail.com</link>  ·  <link href='https://www.linkedin.com/in/yaswanthrajmouli/' color='#dfbd7e'>LinkedIn</link>  ·  <link href='https://github.com/yash249114' color='#dfbd7e'>GitHub</link>", "Contact"),
        paragraph("AI PRODUCT ENGINEER  ·  AI SYSTEMS", "Position"),
    ]

    story += section("Profile Summary")
    story.append(paragraph(
        "Early-career software engineer (B.Tech in Artificial Intelligence &amp; Data Science, KL University, expected May 2027) with hands-on full-stack and backend experience in Next.js, TypeScript, Go and Python. Built APIs, database-backed services and LLM-powered applications, including a cash-flow forecasting platform and a multi-model AI coding agent.",
        "Body",
    ))

    story += section("Education")
    story += [
        paragraph("B.Tech, Artificial Intelligence &amp; Data Science - KL University, Vijayawada <font name='Helvetica' size='7.5' color='#b6a994'>| Jul 2024 - May 2027</font>", "Entry"),
        paragraph("CGPA: 9.4/10 - Expected graduation: May 2027", "Sub"),
        paragraph("Diploma, Mechanical Engineering - Aditya Engineering College, Surampalem <font name='Helvetica' size='7.5' color='#b6a994'>| Oct 2021 - Apr 2024</font>", "Entry"),
        paragraph("Percentage: 87%", "Sub"),
    ]

    story += section("Work Experience")
    story += [
        paragraph("Core Engineering Team Member, CraftoryHub (Startup) <font name='Helvetica' size='7.5' color='#b6a994'>| Apr 2025 - Present</font>", "Entry"),
        bullet("Develop features for CraftoryHub's Next.js and TypeScript web application as a core engineering team member."),
        bullet("Implement backend APIs and database-backed workflows using Prisma."),
        bullet("Troubleshoot build failures, configure environments, and debug and test changes to support deployments."),
    ]

    story += section("Technical Skills")
    for label, values in [
        ("Languages", "Python, TypeScript/JavaScript, Go, SQL"),
        ("Backend &amp; Data", "FastAPI, Gin, Node.js, Prisma, REST APIs, PostgreSQL, MongoDB, Redis, WebSockets"),
        ("Frontend", "React, Next.js, Vite, Tailwind CSS, HTML/CSS"),
        ("AI / LLM", "ML Classification, LLM Integration, AI Agents, Model Routing, OpenRouter, Ollama"),
        ("Tools &amp; Cloud", "Git, Docker, Vitest, GitHub Actions, Linux, AWS, Vercel"),
    ]:
        story.append(paragraph(f"<font color='#eee4d4'><b>{label}:</b></font> {values}", "Skills"))

    story += section("Selected Projects")
    story.extend([
        project("FinFlow - AI Financial Intelligence Platform", "Jan 2026 - Present", "Go, Gin, FastAPI, Next.js, PostgreSQL, Redis, Docker", "https://github.com/yash249114/finflow", "https://finflow-3js0lbb1a-yash249114s-projects.vercel.app", [
            "Built a cash-flow forecasting platform with a Go/Gin API, a Python/FastAPI ML service and a Next.js frontend over PostgreSQL; it classifies bank transactions and forecasts spend.",
            "Cut forecast API latency 118x (3700 ms to 31 ms) with Redis caching; containerized the services with Docker.",
        ]),
        project("Loom - Multi-Provider AI Coding Agent", "Apr 2026 - Present", "TypeScript, Node.js, OpenRouter, Ollama, Vite", "https://github.com/yash249114/loom", "https://loom-agent.vercel.app", [
            "Built a local-first, multi-model AI coding agent in TypeScript/Node.js with model routing, tool execution, session persistence and safety controls.",
            "Added a 3-tier fallback chain for provider rate limits; released open-source v0.1 with 315/315 Vitest tests passing and zero TypeScript errors.",
        ]),
        project("Albus - AI-Assisted Code Assessment Platform", "Nov 2025 - Present", "Python, FastAPI, React, Vite, MongoDB, WebSockets", "https://github.com/yash249114/ai-proctoring-platform", "https://ai-proctoring-platform.vercel.app/", [
            "Built an AI-assisted code assessment platform (FastAPI, React/Vite, MongoDB) with real-time WebSocket feedback after each submission and LLM-based evaluation via OpenRouter.",
            "Deployed on Render, Vercel and MongoDB Atlas.",
        ]),
    ])

    story += section("Certifications")
    story.append(paragraph("AWS Certified Cloud Practitioner - Amazon Web Services <font name='Helvetica' size='7.5' color='#b6a994'>| Jun 2026 - Jun 2028</font>", "Entry"))

    doc.build(story, onFirstPage=page_chrome, onLaterPages=page_chrome)
    (ROOT / "downloads").mkdir(parents=True, exist_ok=True)
    (ROOT / "downloads" / OUTPUT.name).write_bytes(OUTPUT.read_bytes())
    print(OUTPUT)


if __name__ == "__main__":
    build()
