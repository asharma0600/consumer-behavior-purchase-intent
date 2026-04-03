# Consumer Behavior & Purchase Intent Analysis

**Tools:** Python · SQL · Excel  
**Domain:** Market Research · Consumer Insights · Behavioral Segmentation  
**Dataset:** 800-respondent synthetic consumer survey  
**Business Context:** NovaBridge Consumer Goods — VitaCore Daily product launch study

---

## Business Scenario

NovaBridge Consumer Goods is preparing to launch **VitaCore Daily**, a premium wellness supplement, across U.S. markets. Before committing to a launch strategy, the research team was tasked with answering three critical questions:

1. **Which consumer segment** offers the highest purchase conversion potential?
2. **What price point** is each segment willing to pay?
3. **Which marketing channel** most effectively reaches each segment?

This study simulates a full market research engagement — from survey design and data collection through segmentation, behavioral analysis, and a strategic launch brief.

---

## Four Consumer Segments Identified

| Segment | Sample | Avg Purchase Intent | High Intent Rate | Top Channel |
|---|---|---|---|---|
| **Health Champions** | 198 (24.8%) | 4.64 / 5.0 | 100% | Health & Wellness Store |
| **Value Seekers** | 199 (24.9%) | 3.49 / 5.0 | 48.7% | Online / E-commerce |
| **Trend-Driven Millennials** | 194 (24.2%) | 3.38 / 5.0 | 38.1% | Online / E-commerce |
| **Passive Considerers** | 209 (26.1%) | 1.88 / 5.0 | 0% | Grocery Store |

---

## Key Findings

**Targeting:**
- Health Champions are the clear primary target — 4.64/5.0 purchase intent, low price sensitivity (1.61/5.0), and 73.2% brand awareness make them the highest-ROI segment for launch investment
- Trend-Driven Millennials are a strong digital acquisition target — 52.6% prefer online channels and social media influence scores average 4.51/5.0
- Passive Considerers (26.1% of sample) show 1.88/5.0 intent — pre-launch investment in this segment is low ROI

**Pricing:**
- Health Champions: 57.6% willing to pay $40+ — premium positioning is supported
- Value Seekers & Trend-Driven Millennials: clustered at $20–$29 — entry-level SKU recommended

**Regional Launch Priority:**
- Phase 1: Northeast (32.5% Health Champion concentration, 52.5% high intent rate)
- Phase 2: West (27.5% Health Champions, 49.2% high intent)
- Phase 3: South (16.0% Health Champions, 36.8% high intent — awareness building needed first)

---

## Project Structure

```
consumer-behavior-purchase-intent/
│
├── data/
│   ├── survey_raw_data.csv              # 800-respondent consumer survey dataset
│   └── segmented_output.csv            # Enriched dataset with segment labels
│
├── scripts/
│   ├── generate_data.py                # Synthetic survey data generation
│   ├── segmentation_analysis.py        # Segment profiling + purchase intent analysis
│   ├── purchase_intent_queries.sql     # SQL cross-tab and segmentation queries
│   └── generate_excel_report.py       # 4-tab Excel market research brief
│
├── output/
│   └── VitaCore_Market_Research_Brief.xlsx   # Executive deliverable
│
├── requirements.txt
└── README.md
```

---

## Analysis Workflow

```
Consumer Survey (800 respondents)
         ↓
Python — segmentation_analysis.py
• Profile 4 consumer segments by behavioral and demographic attributes
• Calculate purchase intent, price sensitivity, and channel preference per segment
• Identify high-intent respondents and primary purchase drivers
• Export enriched dataset with segment labels
         ↓
SQL — purchase_intent_queries.sql
• Cross-tabulation: income vs intent, age vs segment, region vs intent
• Channel preference by segment (% breakdown)
• Willingness to pay by segment
• Purchase driver analysis — high intent respondents only
         ↓
Excel — VitaCore_Market_Research_Brief.xlsx
• Tab 1: Executive Summary — overall metrics + segment comparison table
• Tab 2: Segment Profiles — detailed persona cards for all 4 segments
• Tab 3: Channel & Price Strategy — decision matrices with conditional formatting
• Tab 4: Launch Recommendations — 11 prioritized strategic recommendations
```

---

## Dataset Columns

| Column | Description |
|---|---|
| respondent_id | Unique identifier |
| age_group | 18–24 / 25–34 / 35–44 / 45–54 / 55+ |
| gender | Male / Female / Non-binary |
| income_bracket | Under $40K / $40K–$70K / $70K–$100K / Over $100K |
| region | Northeast / Midwest / South / West |
| employment_status | Full-time / Part-time / Self-employed / Student / Retired |
| education_level | High School / Some College / Bachelor's / Master's or above |
| health_consciousness | 1–5 scale |
| exercise_frequency | Never / Rarely / Monthly / Weekly / Daily |
| organic_food_preference | 1–5 scale |
| social_media_influence | 1–5 scale |
| price_sensitivity | 1–5 scale (5 = most price sensitive) |
| brand_awareness | Yes / No |
| current_supplement_user | Yes / No |
| purchase_intent | 1–5 scale (5 = definitely will purchase) |
| preferred_channel | Online / Pharmacy / Grocery / Health Store / Doctor |
| max_price_willing_to_pay | $10–$19 / $20–$29 / $30–$39 / $40+ |
| primary_purchase_driver | Health Benefits / Price / Brand Trust / Doctor / Social Media / Referral |
| open_ended_reason | Free-text response |
| consumer_segment | Health Champions / Value Seekers / Trend-Driven Millennials / Passive Considerers |

---

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/asharma0600/consumer-behavior-purchase-intent.git
cd consumer-behavior-purchase-intent

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate synthetic dataset
python scripts/generate_data.py

# 4. Run segmentation and purchase intent analysis
python scripts/segmentation_analysis.py

# 5. Generate Excel market research brief
python scripts/generate_excel_report.py
```

---

## Strategic Recommendations Summary

1. **Primary target:** Health Champions — highest intent, lowest price sensitivity, most brand-aware
2. **Secondary target:** Trend-Driven Millennials — digital-first, social media driven, lower cost to reach
3. **Premium pricing:** $35–$40 for Health Champions; $24.99 entry SKU for Value Seekers and Trend-Driven Millennials
4. **Channel:** Health & Wellness Stores + Doctor partnerships for Health Champions; Online + influencer for Millennials
5. **Launch region:** Northeast first, then West — highest Health Champion concentration and purchase intent rates

---

## Skills Demonstrated

- **Consumer Segmentation** — behavioral and attitudinal profiling across 4 distinct personas
- **Purchase Intent Analysis** — multi-dimensional intent scoring and high-intent segment identification
- **Price Sensitivity Research** — willingness to pay analysis by segment with strategic pricing implications
- **Channel Strategy** — data-driven channel allocation based on segment preference mapping
- **Python** — pandas for data manipulation, profile-based synthetic data generation
- **SQL** — cross-tabulation queries, segment aggregations, regional analysis
- **Excel** — 4-tab stakeholder-ready market research brief with conditional formatting
- **Market Research Methodology** — translating behavioral survey data into a prioritized launch strategy

---

*Synthetic dataset generated for portfolio purposes. Business scenario, company name, and product are fictional.*
