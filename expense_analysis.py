import csv

with open("expenses.csv", mode="r") as file:
    reader = csv.DictReader(file)
    expenses = list(reader)

print(expenses)

for expense in expenses:
    expense['amount'] = int(expense['amount'])
    print(expenses)
    print(type(expenses[0]['amount']))

    # Initialize total variable
total_spent = 0

# Loop through each expense in the list
for expense in expenses:
    total_spent += expense['amount']  # Add each amount to total_spent

# Calculate average spending
average_spent = total_spent / len(expenses)  # len() gives the number of items in the list

# Print the results
print("Total spent:", total_spent)
print("Average spent per transaction:", average_spent)

# Define a function to calculate total spending by category
def total_by_category(expense_list):
    category_totals = {}  # Empty dictionary to store totals for each category

    # Loop through each expense in the list
    for expense in expense_list:
        category = expense['category']  # Get the category of this expense
        amount = expense['amount']      # Get the amount of this expense

        # If the category is already in the dictionary, add the amount
        if category in category_totals:
            category_totals[category] += amount
        # If the category is not in the dictionary, create a new entry
        else:
            category_totals[category] = amount

    return category_totals  # Return the dictionary with totals

# Call the function and store results
category_totals_result = total_by_category(expenses)

# Print the totals per category
print("Total spending by category:")
for category, total in category_totals_result.items():
    print(f"{category}: {total}")

    # Define a function to calculate average spending per category
def average_by_category(expense_list):
    category_totals = {}  # Total spending per category
    category_counts = {}  # Number of transactions per category

    # Loop through each expense
    for expense in expense_list:
        category = expense['category']
        amount = expense['amount']

        # Update total spending
        if category in category_totals:
            category_totals[category] += amount
            category_counts[category] += 1  # Increment the count
        else:
            category_totals[category] = amount
            category_counts[category] = 1  # First transaction

    # Calculate averages
    category_averages = {}  # Dictionary to store average spending
    for category in category_totals:
        category_averages[category] = category_totals[category] / category_counts[category]

    return category_averages

# Call the function
category_averages_result = average_by_category(expenses)

# Print results
print("Average spending per category:")
for category, average in category_averages_result.items():
    print(f"{category}: {average:.2f}")

    import csv  # Ensure csv module is imported

# Open a new CSV file for writing
with open('category_summary.csv', mode='w', newline='') as file:
    writer = csv.writer(file)  # Create a CSV writer object

    # Write the header row
    writer.writerow(['Category', 'Total Spent', 'Average Spent'])

    # Loop through each category and write totals and averages
    for category in category_totals_result:  # category_totals_result from earlier
        total = category_totals_result[category]
        average = category_averages_result[category]
        writer.writerow([category, total, average])

        # Function to calculate advanced statistics per category
def advanced_stats_by_category(expense_list):
    stats = {}  # Dictionary to store all stats per category

    # Loop through each expense
    for expense in expense_list:
        category = expense['category']
        amount = expense['amount']

        # If category already exists, update values
        if category in stats:
            stats[category]['total'] += amount
            stats[category]['count'] += 1
            stats[category]['max'] = max(stats[category]['max'], amount)
            stats[category]['min'] = min(stats[category]['min'], amount)
        # If first time, initialize
        else:
            stats[category] = {
                'total': amount,
                'count': 1,
                'max': amount,
                'min': amount
            }

    # Calculate averages
    for category in stats:
        stats[category]['average'] = stats[category]['total'] / stats[category]['count']

    return stats

# Call the function
category_stats_result = advanced_stats_by_category(expenses)

# Sort categories by total spending descending
sorted_by_total = sorted(category_stats_result.items(), key=lambda x: x[1]['total'], reverse=True)

# Print results
print("Advanced statistics per category (sorted by total spending):")
for category, data in sorted_by_total:
    print(f"{category}: Total={data['total']}, Average={data['average']:.2f}, Max={data['max']}, Min={data['min']}, Count={data['count']}")