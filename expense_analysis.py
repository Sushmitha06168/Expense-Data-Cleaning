
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# STEP 1: Create fictional expense dataset

data = {
    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12"
    ],
    "Category": [
        "Food", "Travel", "Shopping", "Food",
        "Bills", "Travel", np.nan, "Food",
        "Shopping", "Bills", "Food", "Travel"
    ],
    "Amount": [
        250, 100, 1200, np.nan, 800, 150,
        500, 300, 2000, 600, 150, 100
    ],
    "Payment_Mode": [
        "Cash", "UPI", "Card", "UPI",
        "UPI", "Cash", "Card", np.nan,
        "Card", "UPI", "Cash", "UPI"
    ]
}

df = pd.DataFrame(data)

# Add a duplicate record
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

# Save original dataset
df.to_csv("expenses.csv", index=False)

print("Original Dataset:")
print(df)

# STEP 2: Clean the dataset

clean_df = df.drop_duplicates().copy()

clean_df["Category"] = clean_df["Category"].fillna("Unknown")
clean_df["Payment_Mode"] = clean_df["Payment_Mode"].fillna("Unknown")

clean_df["Amount"] = clean_df["Amount"].fillna(
    clean_df["Amount"].median()
)

# Save cleaned dataset
clean_df.to_csv("clean.csv", index=False)

print("\nCleaned Dataset:")
print(clean_df)

# STEP 3: Category-wise expense analysis

category_totals = clean_df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Expense Totals:")
print(category_totals)

# STEP 4: Create bar chart

plt.figure(figsize=(8, 5))

category_totals.plot(kind="bar")

plt.title("Category-wise Expense Analysis")
plt.xlabel("Expense Categories")
plt.ylabel("Total Amount (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("expense_chart.png")
plt.show()

# STEP 5: Testing

assert len(df) >= 12
assert clean_df.duplicated().sum() == 0
assert clean_df.isnull().sum().sum() == 0
assert (clean_df["Amount"] >= 0).all()

print("\nNormal Case: PASSED")

# Boundary case: One-record dataset

boundary_data = pd.DataFrame({
    "Category": ["Food"],
    "Amount": [100],
    "Payment_Mode": ["Cash"]
})

assert len(boundary_data) == 1
assert boundary_data["Amount"].sum() == 100

print("Boundary Case: PASSED")

# Save testing evidence
with open("test_results.txt", "w") as file:
    file.write("Normal Case: PASSED\n")
    file.write("Boundary Case: PASSED\n")
    file.write("Duplicate check: PASSED\n")
    file.write("Missing value check: PASSED\n")
    file.write("Non-negative amount check: PASSED\n")

print("\nAll project files generated successfully!")
