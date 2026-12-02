# Shiptivity: Kanban feature analysis

**Repository:** [ri12oe/-shiptivitas-3](https://github.com/ri12oe/-shiptivitas-3)  
**Feature release:** June 2, 2018  
**Goal:** Identify opportunities to increase daily active users (DAU).

## Daily active users before and after release

![Daily active users before and after release](daily_active_users.svg)

| Period (UTC) | Average daily active users |
| --- | ---: |
| Before: May 26-June 1, 2018 | 6.86 |
| After: June 2-8, 2018 | 11.43 |

Average DAU increased by 4.57 users per day (66.7%) between the two seven-day periods. Here, DAU means distinct users who logged in on a UTC calendar day; days without logins are included as zero. Login activity is a proxy for product activity.

This is an observational comparison, not evidence that the feature caused the increase. The comparison covers only one week on each side and has no control group.

## Daily status changes by card

![Daily status changes by card](daily_card_status_changes.svg)

The chart covers the recorded card history from June 2, 2018 to February 1, 2019. Each colored cell shows the number of transitions for a card on that UTC date; blank cells represent zero. A transition requires different, non-null old and new statuses. Initial card creation and priority-only changes are excluded.

- There were **286 transitions** across **162 of 200 cards**.
- No qualifying transitions were recorded in the first week after release; the first recorded transition was on June 28, 2018.
- The 38 cards without recorded transitions are not necessarily stalled; some may have been created recently.

The available data does not link card changes to individual users. Customer interviews and support tickets were unavailable, so the ideas below are hypotheses rather than confirmed requests.

## Three ideas to increase DAU

### 1. Guided first card

- **Hypothesis:** Helping new users create and move their first card will make the board's value clearer and encourage repeat visits.
- **Expected impact:** Higher DAU per eligible new user and better seven-day retention. Monitor onboarding completion and abandonment.
- **Feature:** Offer an optional walkthrough that creates a sample card and guides the user through moving it between statuses. Record completion and subsequent returns.

### 2. Opt-in activity digest

- **Hypothesis:** A digest of relevant board changes will give users a reason to return on days they otherwise would not log in.
- **Expected impact:** Higher DAU per eligible user and more returning users. Monitor notification opt-outs and complaints.
- **Feature:** Let users opt in to a daily summary of changes on boards they follow, with a link back to the board. Instrument board follows and notification delivery.

### 3. Card follow-up prompts

- **Hypothesis:** Highlighting cards without recent progress will encourage users to revisit their boards and decide what to do next.
- **Expected impact:** Higher DAU per eligible user and more revisits to prompted cards. Monitor prompt dismissals and unwanted notifications.
- **Feature:** Show an optional, configurable in-app prompt for cards without a status transition for a chosen period, linking directly to the card. Record prompt views, dismissals, and subsequent actions.

For each idea, compare eligible users randomly assigned to feature and control groups using average daily logged-in users per eligible user, retention, and the relevant guardrail metrics.

## SQL and reproduction

The [SQL queries](answer.sql) generate the daily DAU comparison and daily status-transition counts by card from [shiptivity.db](shiptivity.db). To regenerate the graphs using Python 3.7+ and SQLite 3.25+:

```shell
python generate_charts.py
```

Run the focused checks with `python -m unittest -v`. Additional detail is available in [findings.md](findings.md).
