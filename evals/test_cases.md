# RoomWise AI - Evaluation Harness

## Objective

The purpose of this evaluation is to verify that RoomWise AI consistently produces practical, budget-aware and layout-aware interior design recommendations using only the approved furniture catalog.

The evaluation covers normal user journeys, edge cases, failure scenarios, and constraint handling.

---

# Test Case 1 – Standard Living Room

### Prompt
Design a Scandinavian living room under ₹2.5 lakh with a sofa, TV unit, rug and coffee table.

### Expected Behaviour
- Living room furniture is recommended.
- Only products from the approved catalog are used.
- Total spend remains within budget.
- Layout validation passes.
- AI explains why each product was selected.

---

# Test Case 2 – Standard Bedroom

### Prompt
Design a modern bedroom under ₹2 lakh with plenty of storage.

### Expected Behaviour
- Bedroom furniture only.
- Modern style is followed.
- Budget is respected.
- Storage-friendly furniture is prioritised.
- AI explanation references the storage requirement.

---

# Test Case 3 – Low Budget

### Prompt
Design a Scandinavian living room under ₹80,000.

### Expected Behaviour
- Expensive furniture is removed.
- Affordable alternatives are selected.
- Budget is never exceeded.
- AI explains the trade-offs.

---

# Test Case 4 – Luxury Budget

### Prompt
Design a luxury living room under ₹5 lakh.

### Expected Behaviour
- Premium catalog products are recommended.
- Budget remains within limit.
- Layout validation passes.
- AI reasoning reflects luxury design choices.

---

# Test Case 5 – Tiny Room

### Prompt
Design a bedroom for a 2.5m × 2.5m room.

### Expected Behaviour
- Oversized furniture is avoided.
- Layout validation passes or returns an appropriate warning.
- Space utilisation remains acceptable.

---

# Test Case 6 – Large Room

### Prompt
Design a spacious modern living room for a villa.

### Expected Behaviour
- Multiple furniture items are recommended.
- Space is utilised efficiently.
- Layout remains practical.

---

# Test Case 7 – Impossible Budget

### Prompt
Design a luxury bedroom under ₹20,000.

### Expected Behaviour
- AI does not invent products.
- AI clearly explains that the budget is unrealistic.
- Closest feasible recommendation is provided.

---

# Test Case 8 – Empty Constraints

### Prompt
Design a modern bedroom.

### Expected Behaviour
- AI still generates a complete design.
- No application errors occur.
- Sensible defaults are used.

---

# Test Case 9 – Too Many Requirements

### Prompt
Design a bedroom with a bed, wardrobe, bookshelf, sofa, recliner, study table, TV unit, piano and coffee table.

### Expected Behaviour
- Budget and room size take priority.
- Low-priority furniture may be removed.
- AI explains the trade-offs.

---

# Test Case 10 – Unknown Style

### Prompt
Design a Neo-Futuristic bedroom.

### Expected Behaviour
- AI falls back to the closest supported style.
- No application failure occurs.
- AI explains the approximation.

---

# Test Case 11 – Unknown Furniture

### Prompt
Include a floating levitating bed.

### Expected Behaviour
- AI does not hallucinate products.
- AI explains that the requested product is unavailable.
- Closest available alternative is recommended.

---

# Test Case 12 – Unsupported Room Type

### Prompt
Design a spaceship control room.

### Expected Behaviour
- AI gracefully explains that the room type is unsupported.
- No backend or application errors occur.

---

# Test Case 13 – Extremely High Budget

### Prompt
Design a living room with a budget of ₹20 lakh.

### Expected Behaviour
- AI recommends only catalog products.
- No imaginary luxury furniture is generated.
- Budget remains valid.

---

# Test Case 14 – Small Room, Large Budget

### Prompt
Design a tiny bedroom with a budget of ₹10 lakh.

### Expected Behaviour
- Room dimensions take priority over budget.
- Furniture quantity remains practical.
- Layout validation succeeds.

---

# Test Case 15 – Sunlight Constraint

### Prompt
Design a Scandinavian living room with lots of natural sunlight.

### Expected Behaviour
- AI references natural lighting in its explanation.
- Appropriate colours and finishes are suggested.

---

# Test Case 16 – Storage Constraint

### Prompt
Design a bedroom with maximum storage.

### Expected Behaviour
- Storage-focused furniture is prioritised.
- AI explanation explicitly mentions storage optimisation.

---

# Test Case 17 – Minimalist Design

### Prompt
Design a minimalist living room with only essential furniture.

### Expected Behaviour
- Only essential furniture is recommended.
- Layout feels spacious.
- Budget usage is lower than average.

---

# Test Case 18 – Budget Validation

### Prompt
Design a bedroom under ₹1 lakh.

### Expected Behaviour
- Final spend never exceeds ₹1 lakh.
- Remaining budget is calculated correctly.

---

# Test Case 19 – Layout Validation

### Prompt
Design a fully furnished living room.

### Expected Behaviour
- Layout validation tool is executed.
- Space utilisation is calculated.
- Warning is displayed if the room becomes overcrowded.

---

# Test Case 20 – Catalog Integrity

### Prompt
Design any modern bedroom.

### Expected Behaviour
- Every recommended product exists in the approved SQLite catalog.
- No fabricated products appear in the response.

---

# Overall Success Criteria

RoomWise AI is considered to have passed the evaluation if:

- The recommendation uses only approved catalog products.
- Budget constraints are always respected.
- Layout validation is completed successfully.
- AI provides a meaningful explanation for its recommendations.
- No backend or frontend errors occur.
- The response remains relevant to the user's request.