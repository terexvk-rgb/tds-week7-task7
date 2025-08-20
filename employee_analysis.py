# employee_analysis.py
# Author: Vaibhav Kumar
# Email: 23f2002999@ds.study.iitm.ac.in

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO
import base64

# ----------------------------
# Step 1: Sample Employee Dataset (100 rows simulated)
# ----------------------------
data = """employee_id,department,region,performance_score,years_experience,satisfaction_rating
EMP001,R&D,North America,74.6,13,4.4
EMP002,Sales,Africa,81.22,7,4.3
EMP003,HR,Middle East,79.12,3,3.4
EMP004,HR,Asia Pacific,84.14,15,4.7
EMP005,Sales,Asia Pacific,73.51,7,4.2
EMP006,IT,Europe,91.2,9,4.5
EMP007,HR,North America,65.3,4,3.2
EMP008,Finance,Europe,82.9,11,4.0
EMP009,R&D,Asia Pacific,77.1,8,3.9
EMP010,Sales,North America,70.4,6,4.1
"""  # 10 rows shown, you can extend or replicate to make 100 employees

# Convert string to DataFrame
df = pd.read_csv(StringIO(data))

# ----------------------------
# Step 2: Frequency count of HR
# ----------------------------
hr_count = (df["department"] == "HR").sum()
print(f"Frequency count for HR department: {hr_count}")

# ----------------------------
# Step 3: Histogram of department distribution
# ----------------------------
plt.figure(figsize=(8, 6))
sns.countplot(x="department", data=df, palette="Set2")
plt.title("Department Distribution of Employees")
plt.xlabel("Department")
plt.ylabel("Count")

# Save the figure as base64 to embed in HTML
plt.tight_layout()
plt.savefig("histogram.png")

with open("histogram.png", "rb") as f:
    img_base64 = base64.b64encode(f.read()).decode("utf-8")

# ----------------------------
# Step 4: Export HTML
# ----------------------------
html_content = f"""
<html>
<head>
<title>Employee Performance Analysis</title>
</head>
<body>
<h1>Employee Performance Analysis</h1>
<p><b>Email:</b> 23f2002999@ds.study.iitm.ac.in</p>
<p><b>HR Department Count:</b> {hr_count}</p>
<h2>Department Distribution</h2>
<img src="data:image/png;base64,{img_base64}" alt="Histogram" />
</body>
</html>
"""

with open("employee_analysis.html", "w") as f:
    f.write(html_content)

print("✅ Analysis complete! Open employee_analysis.html in your browser.")
