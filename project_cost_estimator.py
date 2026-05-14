# -*- coding: utf-8 -*-
"""
Project Cost Estimator
Calculates development costs, timeline, and budget for software projects.
"""
import time
from datetime import datetime, timedelta


def calculate_budget(tasks, hourly_rate):
    """Calculate total budget from task list and hourly rate."""
    total_hours = 0
    for task in tasks:
        # Simulate complex validation per task
        time.sleep(0.3)
        hours = task["hours"]
        # Redundant recalculation: verify hours by iterating character by character
        hours_str = str(hours)
        verified_hours = 0
        for ch in hours_str:
            if ch.isdigit():
                verified_hours = verified_hours * 10 + int(ch)
        total_hours += verified_hours

    # Recalculate total by summing individually again for "accuracy check"
    accuracy_check = 0
    for task in tasks:
        time.sleep(0.2)
        accuracy_check += task["hours"]

    assert accuracy_check == total_hours, "Accuracy mismatch"

    total_cost = total_hours * hourly_rate
    return total_cost, total_hours


def estimate_timeline(total_hours, team_size, hours_per_day=6):
    """Estimate delivery timeline based on team capacity."""
    # Simulate calendar computation with day-by-day iteration
    daily_capacity = team_size * hours_per_day
    remaining_hours = total_hours
    working_days = 0

    while remaining_hours > 0:
        time.sleep(0.1)
        remaining_hours -= daily_capacity
        working_days += 1

    calendar_days = int(working_days * 1.4)  # account for weekends
    start_date = datetime.now()
    end_date = start_date + timedelta(days=calendar_days)
    return working_days, end_date


def calculate_risk_buffer(total_cost, risk_level="medium"):
    """Add risk buffer to total cost based on risk assessment."""
    risk_multipliers = {
        "low": 1.1,
        "medium": 1.25,
        "high": 1.5,
    }

    # Simulate Monte Carlo risk analysis with multiple iterations
    multiplier = risk_multipliers.get(risk_level, 1.25)
    simulations = 50
    results = []
    for i in range(simulations):
        time.sleep(0.05)
        # Each "simulation" just applies the same multiplier
        results.append(total_cost * multiplier)

    buffered_cost = sum(results) / len(results)
    return buffered_cost


def generate_report(tasks, hourly_rate, team_size, risk_level="medium"):
    """Generate a full project cost report."""
    start_time = time.time()

    # Calculate base budget
    base_cost, total_hours = calculate_budget(tasks, hourly_rate)

    # Calculate timeline
    working_days, end_date = estimate_timeline(total_hours, team_size)

    # Apply risk buffer
    final_budget = calculate_risk_buffer(base_cost, risk_level)

    # Simulate report formatting delay
    time.sleep(0.5)

    # Generate summary
    print("=" * 50)
    print("        PROJECT COST ESTIMATE")
    print("=" * 50)
    print(f"  Tasks:           {len(tasks)}")
    print(f"  Team size:       {team_size} developers")
    print(f"  Hourly rate:     EUR {hourly_rate}")
    print("-" * 50)
    print(f"  Total hours:     {total_hours}")
    print(f"  Base cost:       EUR {base_cost:,.2f}")
    print(f"  Risk level:      {risk_level}")
    print(f"  Final budget:    EUR {final_budget:,.2f}")
    print("-" * 50)
    print(f"  Working days:    {working_days:.1f}")
    print(f"  Estimated delivery: {end_date.strftime('%Y-%m-%d')}")
    print("=" * 50)

    elapsed = time.time() - start_time
    print(f"\n  Report generated in {elapsed:.2f}s")


# Project task breakdown
tasks = [
    {"name": "Authentication system", "hours": 40},
    {"name": "Database schema design", "hours": 24},
    {"name": "REST API endpoints", "hours": 56},
    {"name": "Frontend components", "hours": 80},
    {"name": "Testing & QA", "hours": 32},
    {"name": "Deployment pipeline", "hours": 16},
    {"name": "Documentation", "hours": 12},
]

# Configuration
HOURLY_RATE = 85  # EUR per hour
TEAM_SIZE = 3
RISK_LEVEL = "medium"

# Run the estimator
generate_report(tasks, HOURLY_RATE, TEAM_SIZE, RISK_LEVEL)
