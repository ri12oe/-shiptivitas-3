# Three Actionable Ideas to Increase DAU

The following hypotheses are based on the Kanban release analysis. The observed DAU increase was 66.7% between May 26-June 1 and June 2-8, 2018, but the comparison is observational and has no control group. Randomize eligible users for each experiment and measure average daily logged-in users per eligible user.

## 1. Guided first card

### Hypothesis

Helping new users create and move their first card will make the board's value clearer and encourage repeat visits.

### Expected impact

- Primary metric: Higher DAU per eligible new user during the first seven days after account creation.
- Secondary metric: Higher seven-day retention.
- Guardrails: Onboarding completion, onboarding abandonment, and time spent to complete the first task.

### Feature

Offer an optional walkthrough that:

1. Creates a sample card in the user's board.
2. Demonstrates moving the card between statuses.
3. Links to a real board or card for the user's next action.

Instrument walkthrough start, completion, card creation, first status transition, and subsequent logins. Randomly assign eligible new users to the walkthrough or a control experience. Run for at least two weeks and report intent-to-treat results.

## 2. Opt-in activity digest

### Hypothesis

A relevant summary of board changes will give users a reason to return on days they otherwise would not log in.

### Expected impact

- Primary metric: Higher DAU per eligible opted-in user.
- Secondary metric: More returning users and more visits to followed boards.
- Guardrails: Notification opt-outs, complaints, unsubscribes, and delivery failures.

### Feature

Add an opt-in daily digest that:

1. Lists changes on boards the user follows.
2. Highlights new cards, status transitions, and unresolved items.
3. Includes direct links to the relevant board or card.

Begin with instrumentation for board follows and digest delivery. Randomly assign eligible users to the digest or a control, ensure users do not receive unrelated or duplicate notifications, and measure return logins within 24 hours of delivery.

## 3. Card follow-up prompts

### Hypothesis

Highlighting cards that have had no recent status progress will help users decide what to do next and encourage a return to their board.

### Expected impact

- Primary metric: Higher DAU per eligible user.
- Secondary metric: More prompt views and more revisits or actions on prompted cards.
- Guardrails: Prompt dismissals, notification opt-outs, complaints, and prompt fatigue.

### Feature

Add an optional, configurable in-app prompt that:

1. Identifies cards with no status transition for a chosen inactivity period.
2. Shows the card and its last known status.
3. Offers actions such as move, assign, add an update, or dismiss.

Do not treat cards with no recorded transition as definitively stalled. Randomly assign eligible users to an inactivity threshold and control experience, or test one threshold first. Instrument prompt views, dismissals, card revisits, and subsequent status changes.

## Experiment priority

Prioritize **guided first card** first because it targets new-user activation and can be measured early. Test **opt-in activity digest** second because it has a direct return-use case and opt-in controls reduce notification risk. Test **card follow-up prompts** last, with conservative thresholds and dismissal controls, because inactivity can be ambiguous and excessive prompting could create unwanted friction.
