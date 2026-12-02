-- Daily distinct login users and the average for each seven-day period, UTC.
-- Release day is included in the after period.
WITH RECURSIVE days(day) AS (
    SELECT '2018-05-26'
    UNION ALL
    SELECT date(day, '+1 day') FROM days WHERE day < '2018-06-08'
),
daily_logins AS (
    SELECT date(login_timestamp, 'unixepoch') AS day,
           COUNT(DISTINCT user_id) AS active_users
    FROM login_history
    WHERE login_timestamp >= strftime('%s', '2018-05-26')
      AND login_timestamp < strftime('%s', '2018-06-09')
    GROUP BY date(login_timestamp, 'unixepoch')
),
daily AS (
    SELECT days.day,
           CASE WHEN days.day < '2018-06-02' THEN 'before' ELSE 'after' END AS period,
           COALESCE(daily_logins.active_users, 0) AS active_users
    FROM days
    LEFT JOIN daily_logins ON daily_logins.day = days.day
)
SELECT day, period, active_users,
       AVG(active_users) OVER (PARTITION BY period) AS period_average
FROM daily
ORDER BY day;

-- Daily actual status transitions per card over the observed history, UTC.
-- Initial status assignments and unchanged or missing statuses are excluded.
WITH RECURSIVE bounds AS (
    SELECT date(MIN(timestamp), 'unixepoch') AS first_day,
           date(MAX(timestamp), 'unixepoch') AS last_day
    FROM card_change_history
),
days(day) AS (
    SELECT first_day FROM bounds WHERE first_day IS NOT NULL
    UNION ALL
    SELECT date(day, '+1 day') FROM days, bounds WHERE day < last_day
),
transitions AS (
    SELECT cardID, date(timestamp, 'unixepoch') AS day, COUNT(*) AS changes
    FROM card_change_history
    WHERE oldStatus IS NOT NULL AND newStatus IS NOT NULL
      AND oldStatus <> newStatus
    GROUP BY cardID, date(timestamp, 'unixepoch')
)
SELECT days.day, card.id AS card_id, COALESCE(transitions.changes, 0) AS status_changes
FROM days
CROSS JOIN card
LEFT JOIN transitions ON transitions.cardID = card.id AND transitions.day = days.day
ORDER BY card.id, days.day;

