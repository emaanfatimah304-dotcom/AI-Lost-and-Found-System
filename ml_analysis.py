
# 10. Combine cleaned datasets
all_items = pd.concat(
    [cleaned_lost, cleaned_found],
    ignore_index=True
)

# 11. Lost vs Found Items Graph
plt.figure(figsize=(7, 5))

sns.barplot(
    x=["Lost Items", "Found Items"],
    y=[len(cleaned_lost), len(cleaned_found)]
)

plt.title("Lost vs Found Items")
plt.xlabel("Item Type")
plt.ylabel("Number of Items")
plt.tight_layout()

plt.savefig("screenshots/lost_vs_found.png")
plt.show()

# 12. Category Distribution Graph
plt.figure(figsize=(8, 5))

sns.countplot(
    data=all_items,
    x="category"
)

plt.title("Items Category Distribution")
plt.xlabel("Category")
plt.ylabel("Total Items")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("screenshots/category_distribution.png")
plt.show()

# 13. Final Statistics
print("\n--- PROJECT STATISTICS ---")

print("Total Lost Items:", len(cleaned_lost))
print("Total Found Items:", len(cleaned_found))
print("Total Records:", len(all_items))

print("\nCategory Wise Items:")
print(all_items["category"].value_counts())

print("\nData Analysis and Visualization Completed Successfully!")
