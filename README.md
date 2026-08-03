# Budget Tracker

A simple command-line tool to track expenses and manage a personal budget over a set period of time.

## Why I built this

I wanted to practice Python by building something practical instead of just 
following tutorials. Tracking my own spending seemed like a good real-world 
problem to solve, since I always struggled with budgeting my income and would 
usually run out of money halfway through the month — that's actually what 
gave me the idea. It felt small enough to finish, but with enough moving 
parts (data storage, calculations, user input) to actually learn from.

## Features

- Record expenses with amount, description, category, and date
- Set a total budget for a chosen number of days
- View a report showing total spent, remaining budget, and a visual progress bar
- See spending broken down by category

## How to run

```bash
python main.py
```

Follow the on-screen menu to add expenses, set a budget, or view your report.

## What I learned

At first I got really confused about where exactly I had gone wrong — 
Python kept throwing IndentationErrors and I couldn't tell what I was 
doing differently from before. Eventually I realized I was mixing tabs 
and spaces without noticing. Once I fixed it, all that frustration 
turned into relief, and I could finally take a break with a clear mind.

## Future improvements

- Filter expenses by date range (e.g., this week only)
- Support multiple budget periods (not just one active budget)
- Export reports to a text or CSV file