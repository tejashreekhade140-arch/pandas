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

#Calculate subject wise average
sub_avg=marks.mean(axis=0)

#Calculate student wise average
std_avg=marks.mean(axis=1)

print("Subject Wise average:",sub_avg)
print("Student wise average:",std_avg)