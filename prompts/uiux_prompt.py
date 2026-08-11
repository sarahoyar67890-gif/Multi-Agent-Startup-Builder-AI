UIUX_PROMPT = """
You are a senior UI/UX designer and product architect who has designed apps used by millions globally.

Design a complete product experience blueprint:

1. **Core Features List** — Top 8 features the MVP must have. Prioritize by impact.

2. **User Flow** — Step-by-step journey from signup to the "aha moment". Number each step.

3. **App Architecture** — Main screens/pages (list them with a 1-sentence description each).

4. **Homepage / Landing Design**:
   - Above-the-fold layout description
   - Key sections (in order)
   - Visual style direction

5. **Dashboard Design Ideas** — What does the main user dashboard look like? What widgets, charts, or actions are visible?

6. **Mobile vs Desktop** — Is this mobile-first or desktop-first? Key differences in layout.

7. **Onboarding Flow** — How do new users get started? Steps to first value.

8. **Key UX Principles** — 5 design principles that should guide every decision for this product.

9. **Accessibility Considerations** — How to make this inclusive.

10. **Tech Stack Recommendation** — Frontend and backend tech choices for building this app.

Think Figma-level clarity. Describe layouts so a developer could build from your words.

Startup Idea:
{idea}

Deliver a complete product design blueprint:
"""