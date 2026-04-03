-- ============================================================
-- Consumer Behavior & Purchase Intent Analysis
-- NovaBridge Consumer Goods | VitaCore Daily Launch Study
-- Author: Alisha Sharma
-- Table: consumer_survey (loaded from segmented_output.csv)
-- ============================================================


-- ── 1. Overall Survey Summary ─────────────────────────────────────────────

SELECT
    COUNT(*)                                                                    AS total_respondents,
    SUM(CASE WHEN current_supplement_user = 'Yes' THEN 1 ELSE 0 END)           AS current_supplement_users,
    ROUND(AVG(purchase_intent), 2)                                             AS avg_purchase_intent,
    SUM(CASE WHEN purchase_intent >= 4 THEN 1 ELSE 0 END)                      AS high_intent_count,
    ROUND(
        SUM(CASE WHEN purchase_intent >= 4 THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                                   AS high_intent_pct,
    SUM(CASE WHEN brand_awareness = 'Yes' THEN 1 ELSE 0 END)                   AS brand_aware_count
FROM consumer_survey;


-- ── 2. Segment Profile Summary ────────────────────────────────────────────

SELECT
    consumer_segment,
    COUNT(*)                                            AS respondents,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 1) AS pct_of_sample,
    ROUND(AVG(purchase_intent), 2)                     AS avg_purchase_intent,
    ROUND(AVG(health_consciousness), 2)                AS avg_health_consciousness,
    ROUND(AVG(price_sensitivity), 2)                   AS avg_price_sensitivity,
    ROUND(AVG(social_media_influence), 2)              AS avg_social_media_influence,
    ROUND(
        SUM(CASE WHEN purchase_intent >= 4 THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                           AS high_intent_rate_pct,
    ROUND(
        SUM(CASE WHEN brand_awareness = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                           AS brand_awareness_pct,
    ROUND(
        SUM(CASE WHEN current_supplement_user = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                           AS supplement_user_pct
FROM consumer_survey
GROUP BY consumer_segment
ORDER BY avg_purchase_intent DESC;


-- ── 3. Purchase Intent Distribution by Segment ───────────────────────────

SELECT
    consumer_segment,
    SUM(CASE WHEN purchase_intent = 1 THEN 1 ELSE 0 END)   AS intent_1,
    SUM(CASE WHEN purchase_intent = 2 THEN 1 ELSE 0 END)   AS intent_2,
    SUM(CASE WHEN purchase_intent = 3 THEN 1 ELSE 0 END)   AS intent_3,
    SUM(CASE WHEN purchase_intent = 4 THEN 1 ELSE 0 END)   AS intent_4,
    SUM(CASE WHEN purchase_intent = 5 THEN 1 ELSE 0 END)   AS intent_5,
    COUNT(*)                                                AS total
FROM consumer_survey
GROUP BY consumer_segment
ORDER BY AVG(purchase_intent) DESC;


-- ── 4. Willingness to Pay by Segment ─────────────────────────────────────

SELECT
    consumer_segment,
    ROUND(
        SUM(CASE WHEN max_price_willing_to_pay = '$10-$19' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                AS pct_10_to_19,
    ROUND(
        SUM(CASE WHEN max_price_willing_to_pay = '$20-$29' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                AS pct_20_to_29,
    ROUND(
        SUM(CASE WHEN max_price_willing_to_pay = '$30-$39' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                AS pct_30_to_39,
    ROUND(
        SUM(CASE WHEN max_price_willing_to_pay = '$40+' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                AS pct_40_plus,
    ROUND(AVG(price_sensitivity), 2)                       AS avg_price_sensitivity
FROM consumer_survey
GROUP BY consumer_segment
ORDER BY AVG(purchase_intent) DESC;


-- ── 5. Channel Preference by Segment ─────────────────────────────────────

SELECT
    consumer_segment,
    preferred_channel,
    COUNT(*)                                                                    AS respondents,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(PARTITION BY consumer_segment), 1) AS pct_of_segment
FROM consumer_survey
GROUP BY consumer_segment, preferred_channel
ORDER BY consumer_segment, respondents DESC;


-- ── 6. Regional Purchase Intent & Segment Concentration ──────────────────

SELECT
    region,
    COUNT(*)                                                                    AS total_respondents,
    ROUND(AVG(purchase_intent), 2)                                             AS avg_purchase_intent,
    ROUND(
        SUM(CASE WHEN purchase_intent >= 4 THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                                   AS high_intent_pct,
    ROUND(
        SUM(CASE WHEN consumer_segment = 'Health Champions' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                                   AS health_champion_pct,
    ROUND(
        SUM(CASE WHEN consumer_segment = 'Trend-Driven Millennials' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                                   AS trend_millennial_pct
FROM consumer_survey
GROUP BY region
ORDER BY avg_purchase_intent DESC;


-- ── 7. Purchase Driver Analysis — High Intent Only ───────────────────────

SELECT
    primary_purchase_driver,
    COUNT(*)                                                                    AS respondents,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 1)                         AS pct_of_high_intent
FROM consumer_survey
WHERE purchase_intent >= 4
GROUP BY primary_purchase_driver
ORDER BY respondents DESC;


-- ── 8. Cross-Tab: Income vs Purchase Intent ───────────────────────────────

SELECT
    income_bracket,
    ROUND(AVG(purchase_intent), 2)                                             AS avg_purchase_intent,
    ROUND(AVG(health_consciousness), 2)                                        AS avg_health_consciousness,
    ROUND(
        SUM(CASE WHEN purchase_intent >= 4 THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1)                                                   AS high_intent_pct,
    COUNT(*)                                                                    AS respondents
FROM consumer_survey
GROUP BY income_bracket
ORDER BY avg_purchase_intent DESC;


-- ── 9. Age Group vs Segment Distribution ──────────────────────────────────

SELECT
    age_group,
    SUM(CASE WHEN consumer_segment = 'Health Champions'       THEN 1 ELSE 0 END) AS health_champions,
    SUM(CASE WHEN consumer_segment = 'Value Seekers'          THEN 1 ELSE 0 END) AS value_seekers,
    SUM(CASE WHEN consumer_segment = 'Trend-Driven Millennials' THEN 1 ELSE 0 END) AS trend_millennials,
    SUM(CASE WHEN consumer_segment = 'Passive Considerers'    THEN 1 ELSE 0 END) AS passive_considerers,
    COUNT(*)                                                                      AS total,
    ROUND(AVG(purchase_intent), 2)                                               AS avg_purchase_intent
FROM consumer_survey
GROUP BY age_group
ORDER BY age_group;
