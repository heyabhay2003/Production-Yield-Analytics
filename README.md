# Production Yield Analytics

This is a small Python project I created to understand how production yield affects cost and profitability in a dairy manufacturing setup.

The idea was to connect production data (milk input and yield %) with financial data (cost and selling price) and see how small changes in yield impact profit.

## What the model calculates

- Expected product output
- Actual product output
- Total production cost
- Cost per kg
- Revenue
- Profit
- Yield loss (difference between expected and actual output)

## Why this matters

In manufacturing, especially dairy production, even a small drop in yield percentage increases cost per unit and reduces overall profit.

This simple model helped me understand:

- How yield % directly impacts cost per kg
- How raw material cost contributes to total COGS
- How production inefficiency creates financial variance

## Assumptions used in the model

- Milk input: 1000 litres
- Expected yield: 18%
- Actual yield: 16%
- Milk cost: ₹50 per litre
- Other production cost: ₹5000
- Selling price: ₹350 per kg

These values are assumed for simulation and learning purposes.

## Tech used

- Python
- Basic mathematical calculations

---

Created as a learning exercise to explore production analytics and cost modeling.
