"""
Generates the VitaCore Market Research Brief — Excel Report
NovaBridge Consumer Goods | Consumer Behavior & Purchase Intent Study
Author: Alisha Sharma
"""

import pandas as pd
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

df = pd.read_csv("/home/claude/consumer-behavior-purchase-intent/data/segmented_output.csv")

# ── Colours ───────────────────────────────────────────────────────────────
NAVY    = "1F3864"
BLUE    = "2E75B6"
LBLUE   = "DEEAF1"
GREEN   = "E2EFDA"
ORANGE  = "FCE4D6"
YELLOW  = "FFF2CC"
PURPLE  = "EAD1DC"
WHITE   = "FFFFFF"
LGRAY   = "F2F2F2"
DGRAY   = "404040"

SEG_COLORS = {
    "Health Champions":        "C6EFCE",
    "Value Seekers":           "FFEB9C",
    "Trend-Driven Millennials":"BDD7EE",
    "Passive Considerers":     "FCE4D6",
}

def fill(c):   return PatternFill("solid", fgColor=c)
def fnt(c="FFFFFF", bold=True, sz=9): return Font(color=c, bold=bold, size=sz, name="Calibri")
def bdr():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)
def ctr(): return Alignment(horizontal="center", vertical="center", wrap_text=True)
def lft(): return Alignment(horizontal="left",   vertical="center", wrap_text=True)

def sc(ws, r, c, v, f=None, fn=None, al=None):
    cell = ws.cell(row=r, column=c, value=v)
    if f:  cell.fill      = fill(f)
    if fn: cell.font      = fn
    if al: cell.alignment = al
    cell.border = bdr()
    return cell

wb = openpyxl.Workbook()
SEGMENTS = ["Health Champions", "Value Seekers", "Trend-Driven Millennials", "Passive Considerers"]

# ════════════════════════════════════════════════════════════════════
# SHEET 1 — EXECUTIVE SUMMARY
# ════════════════════════════════════════════════════════════════════
ws1 = wb.active
ws1.title = "Executive Summary"
ws1.sheet_view.showGridLines = False

col_widths = [28, 18, 18, 18, 18, 18]
for i, w in enumerate(col_widths, 1):
    ws1.column_dimensions[get_column_letter(i)].width = w

# Title
ws1.row_dimensions[1].height = 35
ws1.merge_cells("A1:F1")
c = ws1.cell(row=1, column=1, value="VitaCore Daily — Consumer Market Research Brief")
c.fill = fill(NAVY); c.font = Font(color="FFFFFF", bold=True, size=15, name="Calibri")
c.alignment = ctr()

ws1.row_dimensions[2].height = 18
ws1.merge_cells("A2:F2")
c = ws1.cell(row=2, column=1, value="NovaBridge Consumer Goods  |  800-Respondent Market Entry Study  |  Prepared by: Research & Insights Team")
c.fill = fill(BLUE); c.font = fnt(sz=9); c.alignment = ctr()

# Overall metrics
ws1.row_dimensions[4].height = 15
ws1.merge_cells("A4:F4")
c = ws1.cell(row=4, column=1, value="STUDY OVERVIEW")
c.fill = fill(BLUE); c.font = fnt(sz=10); c.alignment = lft()

metrics = [
    ("Total Respondents",       "800"),
    ("High Purchase Intent (4-5)", f"{len(df[df['purchase_intent']>=4])} ({round(len(df[df['purchase_intent']>=4])/len(df)*100,1)}%)"),
    ("Current Supplement Users",f"{len(df[df['current_supplement_user']=='Yes'])} ({round(len(df[df['current_supplement_user']=='Yes'])/len(df)*100,1)}%)"),
    ("Brand Awareness",         f"{len(df[df['brand_awareness']=='Yes'])} ({round(len(df[df['brand_awareness']=='Yes'])/len(df)*100,1)}%)"),
    ("Avg Purchase Intent",     f"{round(df['purchase_intent'].mean(),2)} / 5.0"),
    ("Recommended Target",      "Health Champions"),
]
for i, (label, val) in enumerate(metrics):
    col = (i % 3) * 2 + 1
    row = 5 + (i // 3)
    ws1.row_dimensions[row].height = 22
    c1 = ws1.cell(row=row, column=col, value=label)
    c1.fill=fill(LGRAY); c1.font=fnt(DGRAY,True,9); c1.alignment=lft(); c1.border=bdr()
    c2 = ws1.cell(row=row, column=col+1, value=val)
    c2.fill=fill(WHITE); c2.font=fnt("000000",False,9); c2.alignment=ctr(); c2.border=bdr()

# Segment comparison table
ws1.row_dimensions[8].height = 15
ws1.merge_cells("A8:F8")
c = ws1.cell(row=8, column=1, value="CONSUMER SEGMENT COMPARISON")
c.fill = fill(BLUE); c.font = fnt(sz=10); c.alignment = lft()

seg_headers = ["Consumer Segment", "Sample Size", "Avg Intent", "High Intent %", "Price Point", "Top Channel"]
for i, h in enumerate(seg_headers, 1):
    ws1.row_dimensions[9].height = 22
    c = ws1.cell(row=9, column=i, value=h)
    c.fill=fill(LBLUE); c.font=fnt("000000",True,9); c.alignment=ctr(); c.border=bdr()

channel_top = {
    "Health Champions":        "Health & Wellness Store",
    "Value Seekers":           "Online / E-commerce",
    "Trend-Driven Millennials":"Online / E-commerce",
    "Passive Considerers":     "Grocery Store",
}
price_top = {
    "Health Champions":        "$40+",
    "Value Seekers":           "$20-$29",
    "Trend-Driven Millennials":"$20-$29",
    "Passive Considerers":     "$10-$19",
}
for r, seg in enumerate(SEGMENTS, 10):
    s = df[df["consumer_segment"] == seg]
    hi = round(len(s[s["purchase_intent"]>=4])/len(s)*100,1)
    vals = [seg, len(s), round(s["purchase_intent"].mean(),2), f"{hi}%",
            price_top[seg], channel_top[seg]]
    ws1.row_dimensions[r].height = 20
    for i, v in enumerate(vals, 1):
        bg = SEG_COLORS[seg] if i == 1 else (LGRAY if r%2==0 else WHITE)
        c = ws1.cell(row=r, column=i, value=v)
        c.fill=fill(bg); c.font=fnt("000000",i==1,9)
        c.alignment=lft() if i==1 else ctr(); c.border=bdr()

# ════════════════════════════════════════════════════════════════════
# SHEET 2 — SEGMENT PROFILES
# ════════════════════════════════════════════════════════════════════
ws2 = wb.create_sheet("Segment Profiles")
ws2.sheet_view.showGridLines = False
for i, w in enumerate([28,16,22,22,22,16], 1):
    ws2.column_dimensions[get_column_letter(i)].width = w

ws2.merge_cells("A1:F1")
c = ws2.cell(row=1, column=1, value="Consumer Segment Profiles — VitaCore Daily Launch Study")
c.fill=fill(NAVY); c.font=Font(color="FFFFFF",bold=True,size=13,name="Calibri"); c.alignment=ctr()
ws2.row_dimensions[1].height = 30

ws2.merge_cells("A2:F2")
c = ws2.cell(row=2, column=1, value="Four distinct consumer personas identified across 800 respondents")
c.fill=fill(BLUE); c.font=fnt(sz=9); c.alignment=ctr()

row = 4
for seg in SEGMENTS:
    s = df[df["consumer_segment"]==seg]
    sc_color = SEG_COLORS[seg]

    ws2.row_dimensions[row].height = 22
    ws2.merge_cells(f"A{row}:F{row}")
    c = ws2.cell(row=row, column=1, value=f"▸  {seg.upper()}  —  {len(s)} respondents ({round(len(s)/len(df)*100,1)}% of sample)")
    c.fill=fill(sc_color); c.font=fnt("000000",True,10); c.alignment=lft()
    row += 1

    profile_data = [
        ("Avg Purchase Intent",          f"{round(s['purchase_intent'].mean(),2)} / 5.0"),
        ("Avg Health Consciousness",     f"{round(s['health_consciousness'].mean(),2)} / 5.0"),
        ("Avg Price Sensitivity",        f"{round(s['price_sensitivity'].mean(),2)} / 5.0"),
        ("Avg Social Media Influence",   f"{round(s['social_media_influence'].mean(),2)} / 5.0"),
        ("Brand Awareness",              f"{round(len(s[s['brand_awareness']=='Yes'])/len(s)*100,1)}%"),
        ("Current Supplement Users",     f"{round(len(s[s['current_supplement_user']=='Yes'])/len(s)*100,1)}%"),
        ("High Intent Rate (4-5)",       f"{round(len(s[s['purchase_intent']>=4])/len(s)*100,1)}%"),
        ("Top Age Group",                s['age_group'].value_counts().index[0]),
        ("Top Income Bracket",           s['income_bracket'].value_counts().index[0]),
        ("Top Purchase Channel",         s['preferred_channel'].value_counts().index[0]),
        ("Price Willing to Pay",         s['max_price_willing_to_pay'].value_counts().index[0]),
        ("Primary Purchase Driver",      s['primary_purchase_driver'].value_counts().index[0]),
    ]

    for j in range(0, len(profile_data), 2):
        ws2.row_dimensions[row].height = 18
        for k in range(2):
            if j+k < len(profile_data):
                label, val = profile_data[j+k]
                col_offset = k * 3
                c1 = ws2.cell(row=row, column=1+col_offset, value=label)
                c1.fill=fill(LGRAY); c1.font=fnt("000000",True,9); c1.alignment=lft(); c1.border=bdr()
                ws2.merge_cells(f"{get_column_letter(2+col_offset)}{row}:{get_column_letter(3+col_offset)}{row}")
                c2 = ws2.cell(row=row, column=2+col_offset, value=val)
                c2.fill=fill(WHITE); c2.font=fnt("000000",False,9); c2.alignment=ctr(); c2.border=bdr()
        row += 1
    row += 1

# ════════════════════════════════════════════════════════════════════
# SHEET 3 — CHANNEL & PRICE STRATEGY
# ════════════════════════════════════════════════════════════════════
ws3 = wb.create_sheet("Channel & Price Strategy")
ws3.sheet_view.showGridLines = False
for i, w in enumerate([26,18,18,18,18,18], 1):
    ws3.column_dimensions[get_column_letter(i)].width = w

ws3.merge_cells("A1:F1")
c = ws3.cell(row=1, column=1, value="Channel Preference & Price Sensitivity by Segment")
c.fill=fill(NAVY); c.font=Font(color="FFFFFF",bold=True,size=13,name="Calibri"); c.alignment=ctr()
ws3.row_dimensions[1].height = 30

# Channel table
ws3.merge_cells("A3:F3")
c = ws3.cell(row=3, column=1, value="CHANNEL PREFERENCE (% of segment)")
c.fill=fill(BLUE); c.font=fnt(sz=10); c.alignment=lft()

channels = ["Online / E-commerce", "Pharmacy", "Grocery Store", "Health & Wellness Store", "Doctor Recommendation"]
ch_hdrs = ["Segment"] + channels
for i, h in enumerate(ch_hdrs, 1):
    ws3.row_dimensions[4].height = 30
    c = ws3.cell(row=4, column=i, value=h)
    c.fill=fill(LBLUE); c.font=fnt("000000",True,9); c.alignment=ctr(); c.border=bdr()

for r, seg in enumerate(SEGMENTS, 5):
    s = df[df["consumer_segment"]==seg]
    ws3.row_dimensions[r].height = 20
    ws3.cell(row=r,column=1,value=seg).fill=fill(SEG_COLORS[seg])
    ws3.cell(row=r,column=1).font=fnt("000000",True,9)
    ws3.cell(row=r,column=1).alignment=lft(); ws3.cell(row=r,column=1).border=bdr()
    for i, ch in enumerate(channels, 2):
        pct = round(len(s[s["preferred_channel"]==ch])/len(s)*100,1)
        bg = "C6EFCE" if pct >= 30 else (LGRAY if r%2==0 else WHITE)
        c = ws3.cell(row=r, column=i, value=f"{pct}%")
        c.fill=fill(bg); c.font=fnt("000000",False,9); c.alignment=ctr(); c.border=bdr()

# Price table
ws3.merge_cells("A11:F11")
c = ws3.cell(row=11, column=1, value="WILLINGNESS TO PAY (% of segment)")
c.fill=fill(BLUE); c.font=fnt(sz=10); c.alignment=lft()

prices = ["$10-$19", "$20-$29", "$30-$39", "$40+"]
pr_hdrs = ["Segment"] + prices + ["Avg Price Sensitivity"]
for i, h in enumerate(pr_hdrs, 1):
    ws3.row_dimensions[12].height = 22
    c = ws3.cell(row=12, column=i, value=h)
    c.fill=fill(LBLUE); c.font=fnt("000000",True,9); c.alignment=ctr(); c.border=bdr()

for r, seg in enumerate(SEGMENTS, 13):
    s = df[df["consumer_segment"]==seg]
    ws3.row_dimensions[r].height = 20
    ws3.cell(row=r,column=1,value=seg).fill=fill(SEG_COLORS[seg])
    ws3.cell(row=r,column=1).font=fnt("000000",True,9)
    ws3.cell(row=r,column=1).alignment=lft(); ws3.cell(row=r,column=1).border=bdr()
    for i, p in enumerate(prices, 2):
        pct = round(len(s[s["max_price_willing_to_pay"]==p])/len(s)*100,1)
        bg = "C6EFCE" if pct >= 40 else (LGRAY if r%2==0 else WHITE)
        c = ws3.cell(row=r, column=i, value=f"{pct}%")
        c.fill=fill(bg); c.font=fnt("000000",False,9); c.alignment=ctr(); c.border=bdr()
    c = ws3.cell(row=r, column=6, value=round(s["price_sensitivity"].mean(),2))
    c.fill=fill(LGRAY if r%2==0 else WHITE); c.font=fnt("000000",False,9); c.alignment=ctr(); c.border=bdr()

# ════════════════════════════════════════════════════════════════════
# SHEET 4 — RECOMMENDATIONS
# ════════════════════════════════════════════════════════════════════
ws4 = wb.create_sheet("Launch Recommendations")
ws4.sheet_view.showGridLines = False
ws4.column_dimensions["A"].width = 5
ws4.column_dimensions["B"].width = 75

ws4.merge_cells("A1:B1")
c = ws4.cell(row=1, column=1, value="VitaCore Daily — Launch Strategy Recommendations")
c.fill=fill(NAVY); c.font=Font(color="FFFFFF",bold=True,size=13,name="Calibri"); c.alignment=ctr()
ws4.row_dimensions[1].height = 30

recs = [
    (None, "SEGMENTATION STRATEGY", BLUE),
    ("1",  "PRIMARY TARGET: Health Champions (24.8% of sample). Purchase intent 4.64/5.0, low price sensitivity, 73.2% brand awareness. Highest ROI segment for launch investment.", "C6EFCE"),
    ("2",  "SECONDARY TARGET: Trend-Driven Millennials (24.2%). High social media influence (4.51/5.0) and online channel preference (52.6%) make them ideal for digital acquisition at lower cost.", "BDD7EE"),
    ("3",  "DEFER: Passive Considerers. Purchase intent of 1.88/5.0 and low health consciousness signal low conversion probability pre-launch. Revisit post-launch with testimonial campaigns.", "FCE4D6"),
    (None, "PRICING STRATEGY", BLUE),
    ("4",  "Set premium price point at $35-$40 for Health Champions — 57.6% willing to pay $40+. Low price sensitivity (1.61/5.0) means discounting is unnecessary and may signal lower quality.", "C6EFCE"),
    ("5",  "Offer an introductory $24.99 SKU to capture Value Seekers and Trend-Driven Millennials — 57.8% and 57.2% respectively targeted in the $20-$29 range.", "FFEB9C"),
    (None, "CHANNEL STRATEGY", BLUE),
    ("6",  "Health Champions: Prioritize Health & Wellness Stores (29.3%) and Doctor partnerships (21.7%). In-store placement and clinical endorsements are highest-trust touchpoints for this segment.", "C6EFCE"),
    ("7",  "Trend-Driven Millennials: Invest in online/e-commerce (52.6%) and influencer-led social media. This segment is not reachable through traditional retail at meaningful scale.", "BDD7EE"),
    ("8",  "Value Seekers: Grocery store placement (31.2%) and online promotions (31.7%) — this segment shops on convenience and price, not brand loyalty.", "FFEB9C"),
    (None, "REGIONAL LAUNCH PRIORITY", BLUE),
    ("9",  "PHASE 1 — Northeast and West: Highest Health Champion concentration (32.5% and 27.5%) and highest average purchase intent (3.48 and 3.37). Launch resources should be concentrated here.", "C6EFCE"),
    ("10", "PHASE 2 — Midwest: Moderate Health Champion concentration and solid high-intent rate (46.7%). Good secondary expansion market after Phase 1 validation.", "BDD7EE"),
    ("11", "PHASE 3 — South: Lowest high-intent rate (36.8%) and lowest Health Champion concentration (16.0%). Requires brand awareness building before conversion campaigns.", "FCE4D6"),
]

row = 3
for item in recs:
    num, text, bg = item
    ws4.row_dimensions[row].height = 36
    if num is None:
        ws4.merge_cells(f"A{row}:B{row}")
        c = ws4.cell(row=row, column=1, value=text)
        c.fill=fill(bg); c.font=fnt(sz=10); c.alignment=lft(); c.border=bdr()
    else:
        c1 = ws4.cell(row=row, column=1, value=num)
        c1.fill=fill(LGRAY); c1.font=fnt("000000",True,9); c1.alignment=ctr(); c1.border=bdr()
        c2 = ws4.cell(row=row, column=2, value=text)
        c2.fill=fill(bg); c2.font=fnt("000000",False,9); c2.alignment=lft(); c2.border=bdr()
    row += 1

wb.save("/home/claude/consumer-behavior-purchase-intent/output/VitaCore_Market_Research_Brief.xlsx")
print("Excel report saved successfully.")
