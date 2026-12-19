#Bar Chart Using Matplotlib
import matplotlib.pyplot as plt

names = ["Aman", "Ravi", "Rahul", "Sumit"]
marks = [80, 70, 90, 85]

plt.bar(names, marks)

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Performance")

plt.show()