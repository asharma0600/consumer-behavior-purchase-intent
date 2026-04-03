"""
Consumer Behavior & Purchase Intent Analysis — Data Generation
NovaBridge Consumer Goods | VitaCore Daily Launch Study
Author: Alisha Sharma
"""

import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

N = 800

# ── Pools ─────────────────────────────────────────────────────────────────

age_groups    = ["18-24", "25-34", "35-44", "45-54", "55+"]
genders       = ["Male", "Female", "Non-binary / Prefer not to say"]
income_bands  = ["Under $40K", "$40K-$70K", "$70K-$100K", "Over $100K"]
regions       = ["Northeast", "Midwest", "South", "West"]
employment    = ["Full-time", "Part-time", "Self-employed", "Student", "Retired", "Unemployed"]
education     = ["High School", "Some College", "Bachelor's Degree", "Master's or above"]
channels      = ["Online / E-commerce", "Pharmacy", "Grocery Store", "Health & Wellness Store", "Doctor Recommendation"]
price_ranges  = ["$10-$19", "$20-$29", "$30-$39", "$40+"]
drivers       = ["Health Benefits", "Price / Value", "Brand Trust", "Doctor Recommendation",
                 "Social Media Influence", "Friend / Family Recommendation"]
exercise_freq = ["Never", "Rarely", "1-2x per month", "1-2x per week", "3+ times per week"]

open_positive = [
    "I am always looking for ways to improve my daily health routine.",
    "Health supplements are a regular part of my lifestyle and I actively research new products.",
    "I trust brands that are backed by clinical research and transparent ingredients.",
    "My doctor recently recommended I look into daily wellness supplements.",
    "I have seen great results with similar products and would try a new brand.",
    "Maintaining energy and immunity is a top priority for me right now.",
    "I prefer investing in preventive health rather than reactive treatment.",
    "A trusted friend recommended this type of product and I am open to trying it.",
]

open_neutral = [
    "I might consider it if the price is reasonable and reviews are positive.",
    "I am somewhat interested but would need more information before deciding.",
    "It depends on how it compares to what I am currently using.",
    "I would need to see clinical evidence before committing to a purchase.",
    "I am open to it but supplements are not currently a budget priority.",
    "Would consider it if recommended by a healthcare professional.",
]

open_negative = [
    "I do not currently use supplements and am not interested in starting.",
    "I prefer to get nutrients from food rather than supplements.",
    "The market is saturated and I find it hard to trust new brands.",
    "Price is a significant barrier for me when it comes to wellness products.",
    "I have had poor experiences with supplements in the past.",
    "I am skeptical about the effectiveness of most wellness supplements.",
]

# ── Profile-based generation ──────────────────────────────────────────────

rows = []

for i in range(1, N + 1):

    # Assign segment profile probabilistically
    profile = np.random.choice(
        ["health_champion", "value_seeker", "trend_follower", "passive_considerer"],
        p=[0.25, 0.28, 0.22, 0.25]
    )

    # ── Health Champion: high income, high health focus, high intent ───────
    if profile == "health_champion":
        age_group   = np.random.choice(["35-44", "45-54", "55+"], p=[0.35, 0.40, 0.25])
        gender      = np.random.choice(genders, p=[0.42, 0.52, 0.06])
        income      = np.random.choice(["$70K-$100K", "Over $100K"], p=[0.40, 0.60])
        region      = np.random.choice(regions, p=[0.30, 0.18, 0.22, 0.30])
        edu         = np.random.choice(["Bachelor's Degree", "Master's or above"], p=[0.40, 0.60])
        emp         = np.random.choice(["Full-time", "Self-employed", "Retired"], p=[0.55, 0.25, 0.20])
        health_sc   = np.random.choice([4, 5], p=[0.35, 0.65])
        exercise    = np.random.choice(["1-2x per week", "3+ times per week"], p=[0.35, 0.65])
        organic     = np.random.choice([4, 5], p=[0.40, 0.60])
        social_inf  = np.random.choice([1, 2, 3], p=[0.40, 0.35, 0.25])
        price_sens  = np.random.choice([1, 2, 3], p=[0.50, 0.35, 0.15])
        brand_aware = np.random.choice(["Yes", "No"], p=[0.70, 0.30])
        supp_user   = np.random.choice(["Yes", "No"], p=[0.80, 0.20])
        intent      = np.random.choice([4, 5], p=[0.35, 0.65])
        channel     = np.random.choice(channels, p=[0.25, 0.15, 0.10, 0.30, 0.20])
        price       = np.random.choice(["$30-$39", "$40+"], p=[0.40, 0.60])
        driver      = np.random.choice(drivers, p=[0.45, 0.05, 0.25, 0.20, 0.02, 0.03])
        feedback    = random.choice(open_positive)

    # ── Value Seeker: mid income, moderate health, price sensitive ─────────
    elif profile == "value_seeker":
        age_group   = np.random.choice(["25-34", "35-44", "45-54"], p=[0.30, 0.40, 0.30])
        gender      = np.random.choice(genders, p=[0.44, 0.50, 0.06])
        income      = np.random.choice(["Under $40K", "$40K-$70K", "$70K-$100K"], p=[0.30, 0.45, 0.25])
        region      = np.random.choice(regions, p=[0.22, 0.28, 0.30, 0.20])
        edu         = np.random.choice(education, p=[0.15, 0.25, 0.45, 0.15])
        emp         = np.random.choice(["Full-time", "Part-time", "Self-employed"], p=[0.60, 0.25, 0.15])
        health_sc   = np.random.choice([3, 4], p=[0.45, 0.55])
        exercise    = np.random.choice(["1-2x per month", "1-2x per week"], p=[0.45, 0.55])
        organic     = np.random.choice([2, 3, 4], p=[0.30, 0.40, 0.30])
        social_inf  = np.random.choice([2, 3, 4], p=[0.30, 0.40, 0.30])
        price_sens  = np.random.choice([4, 5], p=[0.45, 0.55])
        brand_aware = np.random.choice(["Yes", "No"], p=[0.45, 0.55])
        supp_user   = np.random.choice(["Yes", "No"], p=[0.50, 0.50])
        intent      = np.random.choice([3, 4], p=[0.50, 0.50])
        channel     = np.random.choice(channels, p=[0.30, 0.20, 0.35, 0.10, 0.05])
        price       = np.random.choice(["$10-$19", "$20-$29"], p=[0.45, 0.55])
        driver      = np.random.choice(drivers, p=[0.25, 0.45, 0.15, 0.05, 0.05, 0.05])
        feedback    = random.choice(open_neutral)

    # ── Trend Follower: younger, social media driven, moderate intent ──────
    elif profile == "trend_follower":
        age_group   = np.random.choice(["18-24", "25-34"], p=[0.45, 0.55])
        gender      = np.random.choice(genders, p=[0.38, 0.55, 0.07])
        income      = np.random.choice(["Under $40K", "$40K-$70K"], p=[0.50, 0.50])
        region      = np.random.choice(regions, p=[0.28, 0.18, 0.25, 0.29])
        edu         = np.random.choice(education, p=[0.10, 0.30, 0.45, 0.15])
        emp         = np.random.choice(["Full-time", "Part-time", "Student"], p=[0.40, 0.25, 0.35])
        health_sc   = np.random.choice([3, 4], p=[0.50, 0.50])
        exercise    = np.random.choice(["Rarely", "1-2x per month", "1-2x per week"], p=[0.25, 0.35, 0.40])
        organic     = np.random.choice([2, 3, 4], p=[0.25, 0.45, 0.30])
        social_inf  = np.random.choice([4, 5], p=[0.45, 0.55])
        price_sens  = np.random.choice([3, 4], p=[0.50, 0.50])
        brand_aware = np.random.choice(["Yes", "No"], p=[0.55, 0.45])
        supp_user   = np.random.choice(["Yes", "No"], p=[0.40, 0.60])
        intent      = np.random.choice([3, 4], p=[0.55, 0.45])
        channel     = np.random.choice(channels, p=[0.50, 0.08, 0.15, 0.20, 0.07])
        price       = np.random.choice(["$20-$29", "$30-$39"], p=[0.60, 0.40])
        driver      = np.random.choice(drivers, p=[0.20, 0.20, 0.10, 0.05, 0.35, 0.10])
        feedback    = random.choice(open_neutral + open_positive)

    # ── Passive Considerer: low health focus, low intent ──────────────────
    else:
        age_group   = np.random.choice(age_groups, p=[0.15, 0.20, 0.25, 0.25, 0.15])
        gender      = np.random.choice(genders, p=[0.50, 0.44, 0.06])
        income      = np.random.choice(income_bands, p=[0.35, 0.35, 0.20, 0.10])
        region      = np.random.choice(regions, p=[0.22, 0.28, 0.30, 0.20])
        edu         = np.random.choice(education, p=[0.25, 0.30, 0.35, 0.10])
        emp         = np.random.choice(employment, p=[0.45, 0.20, 0.10, 0.10, 0.10, 0.05])
        health_sc   = np.random.choice([1, 2, 3], p=[0.30, 0.40, 0.30])
        exercise    = np.random.choice(["Never", "Rarely", "1-2x per month"], p=[0.40, 0.35, 0.25])
        organic     = np.random.choice([1, 2, 3], p=[0.35, 0.40, 0.25])
        social_inf  = np.random.choice([1, 2, 3], p=[0.35, 0.35, 0.30])
        price_sens  = np.random.choice([3, 4, 5], p=[0.30, 0.40, 0.30])
        brand_aware = np.random.choice(["Yes", "No"], p=[0.25, 0.75])
        supp_user   = np.random.choice(["Yes", "No"], p=[0.15, 0.85])
        intent      = np.random.choice([1, 2, 3], p=[0.35, 0.40, 0.25])
        channel     = np.random.choice(channels, p=[0.20, 0.25, 0.35, 0.10, 0.10])
        price       = np.random.choice(["$10-$19", "$20-$29"], p=[0.65, 0.35])
        driver      = np.random.choice(drivers, p=[0.20, 0.35, 0.15, 0.15, 0.08, 0.07])
        feedback    = random.choice(open_negative)

    rows.append({
        "respondent_id":            f"R{str(i).zfill(4)}",
        "age_group":                age_group,
        "gender":                   gender,
        "income_bracket":           income,
        "region":                   region,
        "employment_status":        emp,
        "education_level":          edu,
        "health_consciousness":     health_sc,
        "exercise_frequency":       exercise,
        "organic_food_preference":  organic,
        "social_media_influence":   social_inf,
        "price_sensitivity":        price_sens,
        "brand_awareness":          brand_aware,
        "current_supplement_user":  supp_user,
        "purchase_intent":          intent,
        "preferred_channel":        channel,
        "max_price_willing_to_pay": price,
        "primary_purchase_driver":  driver,
        "open_ended_reason":        feedback,
        "segment_profile":          profile,
    })

df = pd.DataFrame(rows)

# ── Segment labels (readable) ─────────────────────────────────────────────
label_map = {
    "health_champion":    "Health Champions",
    "value_seeker":       "Value Seekers",
    "trend_follower":     "Trend-Driven Millennials",
    "passive_considerer": "Passive Considerers",
}
df["consumer_segment"] = df["segment_profile"].map(label_map)

df.to_csv("/home/claude/consumer-behavior-purchase-intent/data/survey_raw_data.csv", index=False)
print(f"Dataset generated: {len(df)} respondents")
print("\nSegment distribution:")
print(df["consumer_segment"].value_counts())
print("\nAverage purchase intent by segment:")
print(df.groupby("consumer_segment")["purchase_intent"].mean().round(2).sort_values(ascending=False))
