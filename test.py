from src.data_handler import *

# Add sample data
add_expense("2026-04-28", 200, "Food", "Lunch")
add_expense("2026-04-28", 500, "Shopping", "Clothes")

# Load and print
df = load_data()
print("All Data:")
print(df)

# Delete first entry
delete_expense(0)

print("\nAfter Deletion:")
print(load_data())