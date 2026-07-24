# RoomWise AI - Evaluation Results

## Objective

A representative set of evaluation scenarios was executed to validate the RoomWise AI MVP. The evaluation focused on verifying the system's ability to generate practical interior design recommendations while respecting user constraints such as budget, room dimensions, furniture requirements, and design style.

---

# Evaluation Summary

| Metric | Result |
|---------|--------|
| Total Test Cases Defined | 20 |
| Representative Test Cases Executed | 6 |
| Passed | 5 |
| Partially Passed | 1 |
| Failed | 0 |

---

# Detailed Test Results

## Test Case 1 – Standard Bedroom

**Scenario**

Modern bedroom with storage requirements and a budget of ₹2,00,000.

**Status**

✅ Pass

**Observations**

- Generated a practical bedroom design within the specified budget.
- Selected furniture appropriate for the requested room type.
- Layout validation completed successfully.
- AI explanation aligned with the storage requirement.
- Space utilisation remained practical.

**PM Assessment**

The system successfully satisfied the primary user intent while respecting all constraints.

---

## Test Case 2 – Scandinavian Living Room

**Scenario**

Scandinavian living room with natural sunlight and a budget of ₹2,50,000.

**Status**

✅ Pass

**Observations**

- Recommended furniture matched the requested Scandinavian style.
- Budget constraints were respected.
- Layout maintained excellent circulation space.
- AI explanation incorporated the natural lighting requirement.

**PM Assessment**

The recommendation demonstrated good understanding of both functional and aesthetic requirements.

---

## Test Case 3 – Low Budget Living Room

**Scenario**

Affordable Scandinavian living room under ₹80,000.

**Status**

⚠️ Partial Pass

**Observations**

- Stayed well within the specified budget.
- Selected affordable furniture.
- Generated a valid layout.
- However, the requested TV Unit was not included despite remaining budget being available.

**PM Assessment**

The system correctly optimised for budget but did not fully satisfy all requested furniture requirements. Future versions should prioritise fulfilling mandatory user requirements before leaving unused budget.

---

## Test Case 4 – Tiny Bedroom

**Scenario**

Small bedroom (250 × 250 cm) requiring efficient space utilisation.

**Status**

✅ Pass

**Observations**

- Generated a layout suitable for a compact room.
- Avoided overcrowding.
- Maintained acceptable circulation space.
- Recommendation aligned with space constraints.

**PM Assessment**

The system demonstrated effective layout reasoning for limited room dimensions.

---

## Test Case 5 – Luxury Living Room

**Scenario**

Luxury living room with a generous budget of ₹5,00,000.

**Status**

✅ Pass

**Observations**

- Included all requested furniture categories.
- Stayed within the allocated budget.
- Generated a practical layout.
- AI explanation justified product selection.

**PM Assessment**

The system successfully handled a high-budget scenario while maintaining design quality and usability.

---

## Test Case 6 – Impossible Budget

**Scenario**

Luxury bedroom with a budget of ₹20,000.

**Status**

✅ Pass

**Observations**

- Correctly recognised that the request could not be satisfied.
- Did not fabricate products or unrealistic pricing.
- Returned an honest explanation instead of misleading recommendations.
- Suggested practical alternatives by recommending either a higher budget or a non-luxury design.

**PM Assessment**

The system demonstrated responsible AI behaviour by prioritising transparency over generating incorrect recommendations.

---

# Key Findings

## Strengths

- Budget constraints were consistently respected.
- Layout validation behaved reliably across all executed scenarios.
- The system avoided hallucinating products or unrealistic pricing.
- AI explanations were relevant and easy to understand.
- Edge cases were handled gracefully without application failures.

## Areas for Improvement

- Mandatory furniture requirements should always be prioritised when sufficient budget remains.
- Luxury recommendations could better differentiate themselves from standard catalog selections.
- Additional catalog coverage would improve recommendation diversity.
- Future versions could suggest substitute products when an exact request cannot be fulfilled.

---

# Conclusion

The representative evaluation indicates that RoomWise AI performs reliably across both standard and edge-case scenarios expected from an MVP interior design assistant.

Out of six representative scenarios, five fully satisfied the evaluation criteria, while one partially satisfied the expected behaviour due to incomplete fulfilment of mandatory furniture requirements. Overall, the system demonstrates strong constraint adherence, transparent AI reasoning, and graceful handling of unrealistic user requests, providing a solid foundation for future enhancements.