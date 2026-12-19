#Student Data Analysis Using Panda
import pandas as pd

data = {
    "Name": ["Aman", "Ravi", "Rahul", "Sumit"],
    "Python": [80, 70, 90, 85],
    "Java": [75, 80, 85, 90]
}

df = pd.DataFrame(data)

df["Total"] = df["Python"] + df["Java"]
df["Average"] = df["Total"] / 2

print(df)
print("Highest Total:", df["Total"].max())
print("Class Average:", df["Average"].mean())