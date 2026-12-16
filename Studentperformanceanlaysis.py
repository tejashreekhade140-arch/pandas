import numpy as np
import matplotlib.pyplot as plt

# Student Names
student=np.array(["Charu","Bharat","Swara","Ashish",])
#marks
marks=np.array([
    [78,67,89,91],
    [78,67,80,90],
    [76,60,89,93],
    [72,65,89,95]
])
subject=["Python","DSA","ADBMS","NT"]
print(marks)
print(subject)

#Calculate subject wise average(Column wise)
sub_avg=marks.mean(axis=0)

#Calculate student wise average(Row wise)
std_avg=marks.mean(axis=1)

print("Subject Wise average:",sub_avg)
print("Student wise average:",std_avg)

# 1. Line Graph - Subjectwise average
plt.plot(
    subject,
    sub_avg,
    color="red",
    marker="o",
    linestyle="-",
    linewidth=1,
    markersize=8  # Fixed: changed 'markersixe' to 'markersize'
)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")  # Fixed: changed 'ylael' to 'ylabel'

plt.ylim(0, 100)
plt.grid(True)
plt.show()

#Bar chart-Stuent wisE average
plt.bar(
    student,std_avg,color=["blue","green","orange","purple","red"]
)
plt.title("Subject wise average")
plt.xlabel("Student")
plt.ylabel("Average marks")

plt.ylim(0, 100)
plt.grid(False)
plt.show()

#Multiple Lines Graph
plt.plot(subject,marks[0],marker="o",label="Charu")
plt.plot(subject,marks[1],marker="s",label="Bharat")
plt.plot(subject,marks[2],marker="^",label="Swara")
plt.plot(subject,marks[3],marker="d",label="Ashish")
plt.plot(subject,marks[1],marker="*",label="Rohan")

plt.title("Subject wise average Student performance")
plt.xlabel("Subjects")
plt.ylabel("marks")

plt.legend()
plt.grid(True)

plt.ylim(0, 100)
plt.show()

#Scatter Plot-Student performance
plt.scatter(
    sub_avg,
    sub_avg[:4],
    color="orange",
    s=100
)

plt.title("Scatter Plot demostration")
plt.xlabel("Subject average")
plt.ylabel("Student average")


plt.grid(True)
plt.show()

