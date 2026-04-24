import pandas as pd
import matplotlib.pyplot as plt

# قراءة البيانات
data = pd.read_csv("data.csv")

print("=== ORIGINAL DATA ===")
print(data)

# احصائيات
avg = data["score"].mean()
median = data["score"].median()
std = data["score"].std()

print("\n=== STATS ===")
print("Average:", avg)
print("Median:", median)
print("Std Dev:", std)

# تصنيف الدرجات
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

data["grade"] = data["score"].apply(grade)

print("\n=== WITH GRADES ===")
print(data)

# حفظ ملف النتيجة
data.to_csv("result.csv", index=False)
print("\nSaved as result.csv")

# الرسم البياني
plt.bar(data["name"], data["score"])
plt.title("Student Scores")
plt.xlabel("Name")
plt.ylabel("Score")

plt.show()