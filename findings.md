# Kanban release: analytics and ideas

## Results

- [Daily active users chart](daily_active_users.svg): average daily distinct login users rose from **6.86** in the seven days before release (2018-05-26 to 2018-06-01) to **11.43** in the seven days starting on release day (2018-06-02 to 2018-06-08). That's an increase of 4.57 users per day, or 66.7%.
- [Daily card status transitions chart](daily_card_status_changes.svg): across all recorded card history, 162 of 200 cards have at least one transition, for 286 transitions total. There were no qualifying status transitions in the first seven days after release; the first recorded transition occurred on 2018-06-28. Hover over a colored cell for its date, card ID, and count; blank cells are zero.

DAU here is the number of distinct users with a login on a UTC calendar day, a proxy for product activity. The averages include days with zero logins. A status transition requires non-null, different old and new statuses; card creation and priority-only or unchanged-status records are not transitions. The status chart covers the full recorded history, 2018-06-02 to 2019-02-01.

The increase is an observational before/after comparison, not proof that the board caused it. No control group, support tickets, or customer interview notes are available, and card history does not identify which user changed a card. The 38 cards without recorded transitions may include recently created cards; this alone does not establish that they are stalled.

## Three ideas to test

These are hypotheses, not confirmed customer requests. For each experiment, randomly assign eligible users to feature and control groups and compare average daily logged-in users per eligible user, alongside retention and guardrail metrics.

### 1. Guided first card

- **Hypothesis:** Helping new users create and move their first card will make the board's value clearer and increase repeat daily visits.
- **Expected impact:** Higher DAU per eligible new user and better seven-day retention; check whether onboarding completion improves without increasing abandonment.
- **Feature:** Offer an optional short walkthrough that creates a sample card and guides the user through moving it between statuses. Add instrumentation for walkthrough completion and subsequent returns.

### 2. Opt-in activity digest

- **Hypothesis:** A useful digest of relevant board changes will give users a reason to return on days they otherwise would not log in.
- **Expected impact:** Higher DAU per eligible user and more returning users; monitor notification opt-outs and complaints as guardrails.
- **Feature:** Let users opt in to a daily summary of changes on boards they follow, with a direct link back to the board. First instrument board follows and notification delivery.

### 3. Card follow-up prompts

- **Hypothesis:** Highlighting cards that have had no recent progress will encourage users to revisit their boards and decide what to do next.
- **Expected impact:** Higher DAU per eligible user and more revisits to prompted cards; monitor prompt dismissal and unwanted notifications.
- **Feature:** Show an optional, configurable in-app prompt for cards with no status transition for a chosen period, linking directly to the card. Instrument prompt views, dismissals, and subsequent actions before assessing impact.
