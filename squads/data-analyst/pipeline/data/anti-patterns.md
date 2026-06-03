# Anti-Patterns — Data Intelligence Hub

## Mistakes That Destroy the Credibility of a Data Analysis

---

## Never Do

### 1. Data without comparative context
**Mistake:** Reporting "We had 45,000 impressions this month."
**Why it's critical:** A number without comparison has no meaning. The reader doesn't know whether it's high, low, or normal.
**Correct:** "45,000 impressions — up 12.3% vs. the prior month and 8.7% above our 30-day historical benchmark."

### 2. Correlation presented as causation
**Mistake:** "The increase in the number of posts caused the 20% growth in reach."
**Why it's critical:** Two simultaneous events are not proof of causation. Other factors (seasonality, an algorithm change, viral content) can explain the same result.
**Correct:** "The 20% growth in reach coincided with the increase in posting frequency — there is a positive correlation (r=0.72), but causation has not been isolated. A controlled test is recommended."

### 3. Vague qualifiers without data
**Mistake:** "The site performed significantly better this month."
**Why it's critical:** "Significantly" communicates nothing without the figure behind it.
**Correct:** "The engagement rate rose from 48.2% to 61.7% — up 28.0% — the largest jump in 6 months."

### 4. Optimizing vanity metrics without a business connection
**Mistake:** Recommending "keep growing followers" because the follower count rose by 500 in the month.
**Why it's critical:** Followers without conversion don't generate revenue. The right metric is what the followers do.
**Correct:** Evaluate the conversion rate from social to site, the acquisition cost via social, and the LTV of leads originating from social.

### 5. Platform ROAS without a cross-reference to GA4
**Mistake:** "Our campaign had an 8x ROAS on Meta Ads."
**Why it's critical:** Meta Ads uses a 7-day click + 1-day view window by default, which systematically inflates conversions vs. GA4 last-click.
**Correct:** "Meta Ads reports an 8x ROAS. GA4 last-click attributes a 3.2x ROAS for the same period — a 150% attribution gap. Using a blended ROAS of 4.8x as a conservative reference."

### 6. Ignoring segmentation and reporting only aggregates
**Mistake:** "The site's engagement rate was 58%."
**Why it's critical:** Aggregates hide actionable signals. Mobile could be at 40% while desktop is at 75%.
**Correct:** Always segment by device, acquisition channel, and geography before presenting any conclusion.

### 7. Recommending imitating a competitor without differentiation
**Mistake:** "Competitor X posts 10x per week — we should do the same."
**Why it's critical:** Imitation without differentiation generates redundant content that competes for the same space with no advantage.
**Correct:** "Competitor X posts 10x/week but with an average ER of 1.8% — below our ER of 3.2% with 5 posts. The differentiation is in quality, not volume. Opportunity: increase quality and maintain the current frequency."

### 8. Outliers ignored or silently excluded
**Mistake:** Calculating the month's average ER without mentioning that a viral post with 150K reach distorts the number.
**Why it's critical:** Outliers can be the most important data (a replicable event or a tracking error).
**Correct:** Identify, document, and classify every outlier: data error, external event, viral content, or structural change. Calculate averages with and without the outlier.

### 9. A static analysis without a monitoring cadence
**Mistake:** Delivering a competitive analysis without defining when it will be updated.
**Why it's critical:** The market changes. A 90-day-old analysis of competitive keywords is obsolete.
**Correct:** Every analysis must include: a recommended review frequency + metrics to monitor continuously + thresholds that trigger an early review.

### 10. Not documenting methodological limitations
**Mistake:** Presenting a conversion analysis without mentioning that 30% of traffic is "Direct" (likely lost attribution/dark social).
**Why it's critical:** Decisions made with incomplete data carry uncommunicated risk.
**Correct:** The methodology section ALWAYS documents: small samples, missing data, attribution windows, exclusions, and inconsistencies across sources.

---

## Always Do

### 1. Contextualize every metric with a double comparison
Always compare against: (a) the prior period AND (b) the industry benchmark or internal goal. A metric without two reference points is incomplete.

### 2. End every insight with "this means that..."
The analyst's value is not in the data — it's in the interpretation. Every insight must answer "then what?" with an explicit business implication.

### 3. Assign a confidence level to every recommendation
Recommendations carry different weights. One based on 3 months of consistent data is different from one based on a single week. The decision-maker needs to know.

### 4. Prioritize recommendations explicitly
Never deliver a list of 5 recommendations without an order of priority. The hierarchy respects the client's time and resources.

### 5. Document what was not found (Gaps)
Missing data is as informative as data present. "We don't have conversion data attributed to social media because UTMs are not configured" is an actionable insight.

---

## Vocabulary to Avoid (Signals a Low-Quality Analysis)

| Amateur Phrase | Professional Replacement |
|---------------|------------------------|
| "improved a lot" | "rose X% vs. the prior period" |
| "significant growth" | "growth of X% above the benchmark of Y%" |
| "good engagement" | "an ER of X%, above the industry benchmark of Y%" |
| "the site is doing well" | "the engagement rate is at X%, Y points above the goal of Z%" |
| "the competitor is strong" | "Competitor X grew X% in organic SOV and captures X% more clicks on our target keywords" |
| "preliminary data suggests" | "a single data point from one period; Confidence: Low — validate in the next cycle" |
| "there was an increase" | "rose X%" |
| "it might be" | "Hypothesis: [statement] — validation requires [data/test]" |
