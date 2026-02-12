# Production Yield & Cost Analysis Model

# Input Data
milk_input_litres = 1000
milk_cost_per_litre = 50
expected_yield_percent = 18
actual_yield_percent = 16
other_costs = 5000
selling_price_per_kg = 350

# Calculations

# Expected Output
expected_output_kg = (milk_input_litres * expected_yield_percent) / 100
actual_output_kg = (milk_input_litres * actual_yield_percent) / 100
total_milk_cost = milk_input_litres * milk_cost_per_litre
total_cost = total_milk_cost + other_costs
cost_per_kg = total_cost / actual_output_kg
revenue = actual_output_kg * selling_price_per_kg
profit = revenue - total_cost

# Yield Variance
yield_variance = expected_output_kg - actual_output_kg

# Output Results
print("Expected Output (kg):", expected_output_kg)
print("Actual Output (kg):", actual_output_kg)
print("Total Production Cost:", total_cost)
print("Cost per kg:", round(cost_per_kg, 2))
print("Revenue:", revenue)
print("Profit:", profit)
print("Yield Variance (kg loss):", yield_variance)
