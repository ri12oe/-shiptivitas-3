"""Generate the analytics SVG charts from answer.sql and shiptivity.db."""

import sqlite3
from datetime import date
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def load_queries():
    statements = []
    current = ""
    for line in (ROOT / "answer.sql").read_text(encoding="utf-8").splitlines(True):
        current += line
        if sqlite3.complete_statement(current):
            statements.append(current)
            current = ""
    if current.strip() or len(statements) != 2:
        raise ValueError("answer.sql must contain exactly two complete statements")
    return statements


def text(x, y, value, extra=""):
    return f'<text x="{x}" y="{y}" {extra}>{escape(str(value))}</text>'


def chart_dau(rows):
    if len(rows) != 14:
        raise ValueError("Expected fourteen daily DAU rows")
    width, height = 1000, 480
    left, top, bottom = 70, 70, 370
    plot_height = bottom - top
    plot_width = 840
    step = plot_width / len(rows)
    maximum = max(1, max(row[2] for row in rows))
    scale_max = max(5, ((maximum + 4) // 5) * 5)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        "<title>Daily active users before and after the Kanban release</title>",
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="Arial, sans-serif" fill="#222">',
        text(70, 28, "Daily active users: seven days before and after release", 'font-size="20" font-weight="bold"'),
        text(70, 50, "Distinct users logging in per UTC day; release 2018-06-02", 'font-size="13"'),
        text(590, 50, f"Before avg: {rows[0][3]:.2f}  |  After avg: {rows[7][3]:.2f}", 'font-size="13" font-weight="bold"'),
    ]
    for tick in range(0, scale_max + 1, 5):
        y = bottom - tick / scale_max * plot_height
        parts.append(f'<line x1="{left}" y1="{y:.2f}" x2="{left + plot_width}" y2="{y:.2f}" stroke="#ddd"/>')
        parts.append(text(left - 10, f"{y + 4:.2f}", tick, 'text-anchor="end" font-size="12"'))
    value_labels = []
    for index, (day, period, users, _) in enumerate(rows):
        x = left + index * step + 8
        y = bottom - users / scale_max * plot_height
        color = "#4679b8" if period == "before" else "#e48038"
        parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{step - 16:.2f}" height="{bottom - y:.2f}" fill="{color}"><title>{day}: {users} users</title></rect>')
        value_labels.append(text(f"{x + (step - 16) / 2:.2f}", f"{y - 6:.2f}", users, 'text-anchor="middle" font-size="12" stroke="white" stroke-width="3" paint-order="stroke"'))
        parts.append(text(f"{x + (step - 16) / 2:.2f}", 392, day[5:], 'text-anchor="middle" font-size="11"'))
    for start, color in [(0, "#245284"), (7, "#a24a10")]:
        average = rows[start][3]
        y = bottom - average / scale_max * plot_height
        x1 = left + start * step
        x2 = x1 + 7 * step
        parts.append(f'<line x1="{x1:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y:.2f}" stroke="{color}" stroke-width="2" stroke-dasharray="6 4"/>')
    parts.extend(value_labels)
    boundary = left + 7 * step
    parts.append(f'<line x1="{boundary:.2f}" y1="{top}" x2="{boundary:.2f}" y2="{bottom}" stroke="#333" stroke-dasharray="3 4"/>')
    parts.append(text(490, 430, "UTC date (MM-DD)", 'text-anchor="middle" font-size="13"'))
    parts.append("</g></svg>")
    return "\n".join(parts)


def chart_changes(rows):
    if not rows:
        raise ValueError("No card history or cards available to graph")
    days = sorted({row[0] for row in rows})
    cards = sorted({row[1] for row in rows})
    if len(rows) != len(days) * len(cards):
        raise ValueError("Expected one status-change count per card and day")
    left, top, cell_width, row_height = 100, 160, 9, 20
    width = left + len(days) * cell_width + 40
    height = top + len(cards) * row_height + 40
    day_index = {day: index for index, day in enumerate(days)}
    card_index = {card: index for index, card in enumerate(cards)}
    maximum = max(row[2] for row in rows)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        "<title>Daily status transitions by card</title>",
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="Arial, sans-serif" fill="#222">',
        text(20, 28, "Daily status transitions by card", 'font-size="20" font-weight="bold"'),
        text(20, 50, f"UTC, {days[0]} to {days[-1]}; blank = 0, number = transition count", 'font-size="13"'),
        text(20, 70, "Only changes between existing, different statuses; card creation excluded", 'font-size="13"'),
        text(20, top - 10, "Card ID", 'font-size="12" font-weight="bold"'),
    ]
    first_day = date.fromisoformat(days[0])
    for index, day in enumerate(days):
        if index % 14 == 0:
            x = left + index * cell_width
            parts.append(f'<line x1="{x}" y1="{top - 4}" x2="{x}" y2="{top + len(cards) * row_height}" stroke="#ddd"/>')
            parts.append(text(x, top - 12, day, f'font-size="10" transform="rotate(-55 {x} {top - 12})"'))
        if (date.fromisoformat(day) - first_day).days != index:
            raise ValueError("Status-change dates must be consecutive")
    for index, card in enumerate(cards):
        y = top + index * row_height
        parts.append(text(left - 10, y + 14, card, 'text-anchor="end" font-size="11"'))
        parts.append(f'<line x1="{left}" y1="{y + row_height}" x2="{left + len(days) * cell_width}" y2="{y + row_height}" stroke="#eee"/>')
    for day, card, count in rows:
        if count:
            x = left + day_index[day] * cell_width
            y = top + card_index[card] * row_height
            intensity = 0.45 + 0.55 * count / maximum
            parts.append(f'<rect x="{x}" y="{y + 2}" width="{cell_width}" height="{row_height - 4}" fill="#165da8" fill-opacity="{intensity:.2f}"><title>Card {card}, {day}: {count} transitions</title></rect>')
            parts.append(text(x + cell_width / 2, y + 14, count, 'text-anchor="middle" font-size="9" fill="white" pointer-events="none"'))
    parts.append("</g></svg>")
    return "\n".join(parts)


def main():
    queries = load_queries()
    with sqlite3.connect(f"{(ROOT / 'shiptivity.db').as_uri()}?mode=ro", uri=True) as connection:
        daily = connection.execute(queries[0]).fetchall()
        changes = connection.execute(queries[1]).fetchall()
    (ROOT / "daily_active_users.svg").write_text(chart_dau(daily), encoding="utf-8")
    (ROOT / "daily_card_status_changes.svg").write_text(chart_changes(changes), encoding="utf-8")


if __name__ == "__main__":
    main()
