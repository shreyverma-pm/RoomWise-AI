# Decision Log – AI Interior Design Agent (MVP)

### Project Scope & Strategy

When users try to design a room, they face two main problems: budget uncertainty and spatial confusion ("Will this sofa actually fit in my room?").

My goal was to build a proof-of-concept AI agent that transforms a noisy customer brief into a realistic, fully priced room layout—without hallucinating fake furniture or breaching the user's budget.

-------------------------------------------------------------

### Included in the MVP

- Understand a customer's room brief from natural language
- Search the provided catalog for suitable furniture
- Recommend products based on room type, style and customer requirements
- Keep recommendations within the customer's budget
- Validate that the selected furniture fits the room
- Generate a design summary with product recommendations, budget breakdown and AI explanation
- Build an evaluation harness to verify the agent across normal and edge-case scenarios

### Out of Scope

The following features were intentionally left out.

- Multi-room or whole-home planning
- 3D room visualisations or mood boards
- AR/VR experiences
- User authentication and saved projects
- Checkout and order placement
- Real-time inventory and pricing

These are valuable features, but they do not directly improve the core decision-making capability of the AI agent. My priority was to make one workflow reliable before expanding the product.

-------------------------------------------------------------

# Assumptions

Since the assessment allowed the MVP scope to be defined, I made the following assumptions during development.

- The provided catalog is the single source of truth for all furniture recommendations.
- Customers are looking for products they can actually purchase rather than inspirational concepts.
- Room dimensions provided by customers are reasonably accurate.
- A heuristic-based layout validation is sufficient for an MVP and does not need CAD-level precision.
- The objective of the product is to support purchase decisions rather than produce final interior designs.

-------------------------------------------------------------

# Key Product Decisions

## 1. Use the catalog as the source of truth
One of the first decisions I made was to ensure that every recommendation comes from the provided catalog.

### Why
The biggest risk in AI recommendation systems is hallucination. If the AI recommends products that do not exist, the customer cannot act on the recommendation. Restricting recommendations to the catalog ensures that every suggested product is real and purchasable.

### Trade-off
The quality of recommendations depends on the quality and coverage of the catalog. If the catalog is limited, the recommendations will also be limited.

---

## 2. Separate recommendation logic from AI explanation
Instead of allowing the LLM to decide everything, I designed the workflow so that the AI explains the recommendations while deterministic tools handle catalog search, budget validation and layout checks.

### Why
Budget validation and layout checks are objective problems with clear rules. These are better handled through deterministic logic, while the LLM adds value by understanding the customer's request and explaining the final recommendation in natural language.

### Trade-off
The workflow becomes slightly more structured, but the recommendations become significantly more reliable.

---

## 3. Validate the budget before returning recommendations
The agent always checks the running total before presenting the final design.

### Why
Customers should never receive recommendations that silently exceed their budget. Budget is one of the customer's strongest constraints, so it should be enforced by the system rather than estimated by the AI.

### Trade-off
In some cases, the design may include fewer items than requested if the budget is insufficient.

---

## 4. Validate room fit before finalising the design
The agent performs a layout check before returning the recommendation.

### Why
A product may match the customer's style and budget but still be impractical if it does not fit the room. Including a layout validation step improves recommendation quality and avoids unrealistic suggestions.

### Trade-off
The current implementation uses a simple heuristic and does not calculate exact furniture placement.

---

## 5. Prefer transparency over impressive-looking answers
While testing the system, I encountered scenarios where the customer's requirements could not realistically be satisfied within the available budget.

Initially, the AI simply returned that no suitable furniture could be selected. Although technically correct, this was not a good customer experience.

I changed the behaviour so that the AI clearly explains why the request cannot be fulfilled and suggests realistic alternatives, such as increasing the budget or selecting a standard design instead of a luxury one.

### Why
I believe users trust products that clearly communicate limitations instead of pretending to have an answer.

-------------------------------------------------------------

# How I Directed AI Tools

AI tools helped me build the MVP faster, but I treated them as collaborators rather than decision makers.

Throughout the project I:

- Used Cursor to accelerate development.
- Used ChatGPT to brainstorm product approaches, evaluate trade-offs, refine prompts and think through edge cases.
- Refined prompts until the AI consistently produced structured outputs.
- Reviewed generated code instead of accepting the first implementation.
- Tested multiple scenarios to understand where the AI behaved well and where it did not.
- Improved prompts and system behaviour whenever the user experience felt incomplete.
- Built an evaluation harness instead of relying only on successful demo cases.

One example was the impossible budget scenario. The initial behaviour was technically correct but not helpful for users. I changed the prompts and response so that the AI explains the limitation and recommends practical alternatives instead of simply returning an empty result.

This reinforced an important lesson for me: AI-generated output should always be reviewed through a product lens before becoming part of the customer experience.

-------------------------------------------------------------

### Agent Design & Tool Use

Rather than asking a single AI model to guess everything in one shot—which leads to budget errors and made-up products—I designed an Iterative AI Agent Loop. The AI thinks, calls targeted tools to gather facts, checks its own work, and adjusts its plan before answering the user.

# The 3 Core Agent Tools

1. Catalog Search Tool: Finds real furniture matching the user's preferred style, price range, and availability. If an item is missing dimensions or pricing, the tool alerts the AI to pick a better alternative.

2. Budget Tracker Tool: Acts as a real-time calculator. If the selected furniture exceeds the customer’s budget limit, it flags the issue so the AI can swap out non-essential items for budget-friendly alternatives.

3. Room Fit Checker: Checks total furniture area against room dimensions to ensure the space feels comfortable and isn't overcrowded.

-------------------------------------------------------------

# Evaluation and Learnings

Running representative evaluation scenarios was one of the most valuable parts of this exercise.

The evaluation confirmed that the agent:

- Consistently respected budget constraints.
- Recommended only products available in the catalog.
- Successfully handled layout validation for the tested scenarios.
- Gracefully handled impossible budget cases without hallucinating products.

The evaluation also helped identify limitations. In one scenario, the system did not recommend all requested furniture despite having remaining budget. Instead of treating this as a successful outcome, I documented it as a known limitation because I believe understanding failures is just as important as demonstrating successes.

-------------------------------------------------------------

# What Would Break in Production

Although the MVP satisfies the assessment requirements, I would not consider it production ready.

## Product Risks
- Limited catalog coverage will reduce recommendation quality.
- Recommendations are not personalised based on customer preferences or previous interactions.
- The system currently generates a single recommendation rather than multiple alternatives.

## Technical Risks
- Layout validation is heuristic rather than physically accurate.
- Product prices and availability are assumed to remain static.
- The system does not handle dynamic inventory updates.
- There is no feedback loop to improve recommendations over time.

These are acceptable trade-offs for an MVP, but they would need to be addressed before scaling the product.

-------------------------------------------------------------

# What I Would Build Next

If I continued developing this product, my priorities would be:

1. Improve catalog coverage and recommendation quality.
2. Recommend alternative products when preferred items are unavailable.
3. Generate multiple design options for different budgets.
4. Integrate real-time inventory and pricing.
5. Learn from customer feedback to improve future recommendations.
6. Add visual room layouts alongside the shopping plan.

-------------------------------------------------------------

# Reflection

The biggest learning from this exercise was that building an AI product is not about letting the model make every decision.

At the beginning, I assumed the AI should generate the complete solution. During development and testing, I realised that a more reliable approach is to combine AI with deterministic tools.

The AI is responsible for understanding the customer's intent and communicating recommendations in a natural way, while deterministic logic ensures that products are real, budgets are respected and recommendations remain practical.

That balance produced a much more trustworthy product than relying entirely on the model.

More importantly, this exercise reinforced that an AI Product Manager's role is not simply to use AI tools, but to guide them, evaluate their outputs, identify their limitations and shape them into a product that users can trust.