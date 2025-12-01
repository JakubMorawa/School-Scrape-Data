import json
import matplotlib.pyplot as plt

with open("schoolsData.json", "r", encoding="utf-8") as f:
    data = json.load(f)

x_vals = []
y_vals = []
data_points_counted = 0
for school in data:
    try:
        var1Name = "School Score"
        var2Name = "school_percent_proficient_in_math"
        var1 = data[school][var1Name]
        var2 = data[school][var2Name]  # example key

        # Skip if missing or not a number
        try:
            var1 = float(var1)
            var2 = float(var2)
        except (TypeError, ValueError):
            continue

        x_vals.append(var1)
        y_vals.append(var2)
        i+=1
    except:
        pass
    
def formated(text):
    return text.replace("_", " ").capitalize()

print(data_points_counted)
plt.scatter(x_vals, y_vals)
plt.xlabel(formated(var1Name))
plt.ylabel(formated(var2Name))
plt.title(f"{formated(var1Name)} vs. {formated(var2Name)}")
plt.show()
