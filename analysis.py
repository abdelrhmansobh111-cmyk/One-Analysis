import pandas as pd
import matplotlib.pyplot as plt

# قراءة البيانات
data = pd.read_csv("data.csv")

# عرض البيانات
print("=== Data ===")
print(data)

# احصائيات
avg = data["score"].mean()
max_score = data["score"].max()
min_score = data["score"].min()

print("\n=== Statistics ===")
print("Average:", avg)
print("Max:", max_score)
print("Min:", min_score)

# فلترة (اللي درجاتهم أكبر من 85)
high_scores = data[data["score"] > 85]

print("\n=== High Scores (>85) ===")
print(high_scores)

# ترتيب تنازلي
sorted_data = data.sort_values(by="score", ascending=False)

print("\n=== Sorted Data ===")
print(sorted_data)

# رسم بياني
plt.bar(data["name"], data["score"])
plt.title("Student Scores")
plt.xlabel("Name")
plt.ylabel("Score")
plt.show()