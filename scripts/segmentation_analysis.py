"""
Consumer Behavior & Purchase Intent Analysis
NovaBridge Consumer Goods | VitaCore Daily Launch Study
Author: Alisha Sharma
GitHub: https://github.com/asharma0600/consumer-behavior-purchase-intent

Research objective:
  Identify which consumer segment offers the highest purchase conversion
  potential for a new wellness supplement launch, and determine the
  optimal price point and marketing channel for each segment.
"""

import pandas as pd
import numpy as np

df = pd.read_csv("data/survey_raw_data.csv")
print(f"Loaded {len(df)} survey respondents\n")

SEGMENTS = ["Health Champions", "Value Seekers", "Trend-Driven Millennials", "Passive Considerers"]

# ── 1. Overall Survey Summary ─────────────────────────────────────────────

print("=" * 60)
print("VITACORE DAILY — CONSUMER RESEARCH SUMMARY")
print("NovaBridge Consumer Goods | Market Entry Study")
print("=" * 60)
print(f"Total Respondents      : {len(df)}")
print(f"Current Supplement Users: {len(df[df['current_supplement_user']=='Yes'])} ({round(len(df[df['current_supplement_user']=='Yes'])/len(df)*100,1)}%)")
print(f"Brand Awareness        : {len(df[df['brand_awareness']=='Yes'])} ({round(len(df[df['brand_awareness']=='Yes'])/len(df)*100,1)}%)")
print(f"Overall Avg Purchase Intent: {round(df['purchase_intent'].mean(),2)} / 5.0")
high_intent = df[df["purchase_intent"] >= 4]
print(f"High Intent (4-5)      : {len(high_intent)} respondents ({round(len(high_intent)/len(df)*100,1)}%)")

# ── 2. Segment Profiles ───────────────────────────────────────────────────

print("\n" + "=" * 60)
print("CONSUMER SEGMENT PROFILES")
print("=" * 60)

for seg in SEGMENTS:
    s = df[df["consumer_segment"] == seg]
    print(f"\n▸ {seg.upper()} (n={len(s)}, {round(len(s)/len(df)*100,1)}% of sample)")
    print(f"  Avg Purchase Intent     : {round(s['purchase_intent'].mean(),2)} / 5.0")
    print(f"  Avg Health Consciousness: {round(s['health_consciousness'].mean(),2)} / 5.0")
    print(f"  Avg Price Sensitivity   : {round(s['price_sensitivity'].mean(),2)} / 5.0")
    print(f"  Avg Social Media Influence: {round(s['social_media_influence'].mean(),2)} / 5.0")
    print(f"  Brand Awareness         : {round(len(s[s['brand_awareness']=='Yes'])/len(s)*100,1)}%")
    print(f"  Current Supplement Users: {round(len(s[s['current_supplement_user']=='Yes'])/len(s)*100,1)}%")
    print(f"  Top Age Group           : {s['age_group'].value_counts().index[0]}")
    print(f"  Top Income Bracket      : {s['income_bracket'].value_counts().index[0]}")
    print(f"  Top Preferred Channel   : {s['preferred_channel'].value_counts().index[0]}")
    print(f"  Top Price Willing to Pay: {s['max_price_willing_to_pay'].value_counts().index[0]}")
    print(f"  Top Purchase Driver     : {s['primary_purchase_driver'].value_counts().index[0]}")

# ── 3. Purchase Intent by Segment ─────────────────────────────────────────

print("\n" + "=" * 60)
print("PURCHASE INTENT DISTRIBUTION BY SEGMENT")
print("=" * 60)
print(f"{'Segment':<28} {'Avg Intent':>10} {'High Intent%':>14} {'Sample':>8}")
print("-" * 62)
for seg in SEGMENTS:
    s = df[df["consumer_segment"] == seg]
    hi = len(s[s["purchase_intent"] >= 4])
    print(f"{seg:<28} {round(s['purchase_intent'].mean(),2):>10} {str(round(hi/len(s)*100,1))+'%':>14} {len(s):>8}")

# ── 4. Price Sensitivity & Willingness to Pay ─────────────────────────────

print("\n" + "=" * 60)
print("PRICE SENSITIVITY & WILLINGNESS TO PAY BY SEGMENT")
print("=" * 60)
price_order = ["$10-$19", "$20-$29", "$30-$39", "$40+"]
wtp = df.groupby(["consumer_segment", "max_price_willing_to_pay"]).size().unstack(fill_value=0)
wtp = wtp.reindex(columns=price_order, fill_value=0)
wtp_pct = wtp.div(wtp.sum(axis=1), axis=0).mul(100).round(1)
print(wtp_pct.to_string())

# ── 5. Channel Preference by Segment ─────────────────────────────────────

print("\n" + "=" * 60)
print("PREFERRED PURCHASE CHANNEL BY SEGMENT")
print("=" * 60)
channel_pivot = df.groupby(["consumer_segment", "preferred_channel"]).size().unstack(fill_value=0)
channel_pct = channel_pivot.div(channel_pivot.sum(axis=1), axis=0).mul(100).round(1)
print(channel_pct.to_string())

# ── 6. Regional Purchase Intent ───────────────────────────────────────────

print("\n" + "=" * 60)
print("PURCHASE INTENT & HIGH INTENT RATE BY REGION")
print("=" * 60)
for region in df["region"].unique():
    r = df[df["region"] == region]
    hi = len(r[r["purchase_intent"] >= 4])
    hc = len(r[r["consumer_segment"] == "Health Champions"])
    print(f"  {region:<12}: Avg Intent {round(r['purchase_intent'].mean(),2)} | High Intent {round(hi/len(r)*100,1)}% | Health Champions {round(hc/len(r)*100,1)}%")

# ── 7. Purchase Driver Analysis ───────────────────────────────────────────

print("\n" + "=" * 60)
print("PRIMARY PURCHASE DRIVER — HIGH INTENT RESPONDENTS (Intent 4-5)")
print("=" * 60)
hi_df = df[df["purchase_intent"] >= 4]
driver_counts = hi_df["primary_purchase_driver"].value_counts()
for driver, count in driver_counts.items():
    pct = round(count / len(hi_df) * 100, 1)
    print(f"  {driver:<35}: {count:>4} respondents ({pct}%)")

# ── 8. Key Strategic Recommendations ──────────────────────────────────────

print("\n" + "=" * 60)
print("KEY FINDINGS & LAUNCH RECOMMENDATIONS")
print("=" * 60)

hc = df[df["consumer_segment"] == "Health Champions"]
tf = df[df["consumer_segment"] == "Trend-Driven Millennials"]

print(f"""
1. PRIMARY TARGET — Health Champions ({round(len(hc)/len(df)*100,1)}% of sample)
   Purchase intent: {round(hc['purchase_intent'].mean(),2)}/5.0 | High intent rate: {round(len(hc[hc['purchase_intent']>=4])/len(hc)*100,1)}%
   Recommended price point: $30-$39 or $40+ (low price sensitivity)
   Top channel: {hc['preferred_channel'].value_counts().index[0]}
   Key message: Clinical health benefits + premium brand positioning

2. SECONDARY TARGET — Trend-Driven Millennials ({round(len(tf)/len(df)*100,1)}% of sample)
   Purchase intent: {round(tf['purchase_intent'].mean(),2)}/5.0 | Social media influence: {round(tf['social_media_influence'].mean(),2)}/5.0
   Recommended price point: $20-$29 (price-conscious but aspirational)
   Top channel: {tf['preferred_channel'].value_counts().index[0]}
   Key message: Lifestyle branding + influencer-driven social content

3. LAUNCH REGION — Prioritize West and Northeast
   West: Highest concentration of Health Champions ({round(len(df[(df['region']=='West') & (df['consumer_segment']=='Health Champions')])/len(df[df['region']=='West'])*100,1)}%)
   Northeast: Second highest average purchase intent

4. DO NOT PRIORITIZE — Passive Considerers
   Purchase intent: 1.88/5.0 — investment in this segment pre-launch is low ROI
   Recommend re-engagement campaign post-launch based on early adopter testimonials
""")

# ── 9. Export enriched output ──────────────────────────────────────────────

df.to_csv("data/segmented_output.csv", index=False)
print("=" * 60)
print("OUTPUT SAVED: data/segmented_output.csv")
print("=" * 60)
