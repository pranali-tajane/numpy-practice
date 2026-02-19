#Monthly performance score of emplyess in 3 department (3 column , take 4 employees)
import numpy as np
from  openpyxl import Workbook

#employee X department
scores =np.array([
    [80,75,90],
    [60,70,65],
    [85,88,92],
    [50,55,60]
])#(4,3)

bonus_score =np.array([5,3,2]) #bonus per dept

#compute final score #broadcasting
final_score = scores + bonus_score
print(final_score)

employees = ["Prans","Sona","Akki","Lux"]
departments = ["Dept1","Dept2","Dept3"]

wb = Workbook()
ws = wb.active

ws.append(["Employees"] + departments )
for emp, score in zip(employees,scores):   # "Prans" [80,75,90] # python can not add list + numpy array
 ws.append([emp] + score.tolist()) #[Prans , 80 , 75 , 90]

ws.append([])

ws.append(["Departments"] + ["bonus_score"] )
for  department, b in zip(departments,bonus_score):
    #ws.append([department] + bonus_score.tolist())
     ws.append([department] + [b])

ws.append([])

#Score table
ws.append(["Employee score with bonus"])
#Header row
ws.append(["Employees"] + departments )
for index , employee_value in enumerate(employees):
       ws.append([employee_value] + final_score[index].tolist()) 
print(list(enumerate(employees)))#[(0, 'Prans'), (1, 'Sona'), (2, 'Akki'), (3, 'Lux')]


# Find 1.best avg score , 2.worst employee
#np.mean(array)
#np.mean(array,axis=none,dtype=None,out=None,keepdims=False)

#AVG , maths
avg_score_row =np.mean(final_score,axis=1,dtype=int)
print("avg score of emplyee , axis= 1 , for rows",avg_score_row)
#best employee
best_avg_score =np.max(avg_score_row) # score
print("best employee max(avg)",best_avg_score)
best_index = np.argmax(avg_score_row) # index of best avg
print("best employee max(avg)",best_index)
#worst employee
worst_avg_score =np.min(avg_score_row)  #score
print("worst employee max(avg)",worst_avg_score)
worst_index = np.argmin(avg_score_row)
print("worst employee max(avg)",worst_index) #index

# Blank row
ws.append([])
ws.append(["Category", "Employee" , "AVG_SCORE"])
#will throw error , as ws.append excepts only one list , tuple , dist ,
#everything must be in  pink braket , in one list
#ws.append(["Best Employee", employees[best_index]],best_avg_score)
#ws.append(["Worst Employee", employees[worst_index]],worst_avg_score)
#correct
ws.append(["Best Employee", employees[best_index],best_avg_score])
ws.append(["Worst Employee", employees[worst_index],worst_avg_score])

ws.append([])
ws.append(["Overall Average", np.mean(scores)])  # overall avg , full matrix
#error
#Row:| Label |  [85, 68, 91, 58] |  my code
#excel wants - | Label | 85 | 68 | 91 | 58 |
#ws.append(["Overall Average per row",["Employee Averages"] + avg_score_row.tolist()]) # error
ws.append([])
ws.append(["Overall Average per row/employee"])
ws.append(["Employee Averages"] + avg_score_row.tolist())

ws.append([])
#find employee name and score  whose average score  > 80 #boolean indexing
High_avg_index = np.where(avg_score_row > 80) #returns tuple 
print("High_avg_index",High_avg_index) #High_avg_index (array([0, 2], dtype=int64),)

#Get the 1-D array of indices
(high_idx,) = np.where(avg_score_row > 80)  # high_idx is array([0, 2])
ws.append(["Employees having avg_score above 80"])
ws.append(["Employee", "Score"])
for i in high_idx:
    ws.append([employees[i], avg_score_row[i]])

#ERROR
#for I in High_avg_index:
  #ws.append([employees[HI] , avg_score_row[HI]])

#High_avg_index =  (array([0, 2], dtype=int64),)
#np.where returns a tuple of arrays—not the array directly.# (array([0, 2]),).
#When you do for HI in High_avg_index:, you’re iterating over the tuple, so:
#On the first (and only) iteration, HI is the entire array array([0, 2]), 
# not a single index like 0
#Then employees[HI] fails if employees is a Python list,
#because lists can only be indexed by ints or slices—not by a NumPy array.
#(If employees were a NumPy array, employees[HI] would work and return a subarray.)


#find employee whose average score  > 80 #boolean indexing
employee_score_morethan80 = avg_score_row[avg_score_row > 80] #only gives score and not employee name
print("employees have more than 80 score",employee_score_morethan80)

ws.append([])
#Employee(row) 1 and 3 for department(column)1 and 3 #Fancy indexing
employee1_3 = scores[[0,2]]
print(employee1_3)
employee1_3 = scores[[0, 2]][:, [0, 2]]
print("1 t0 3 employee , and 1 to 3 dept",employee1_3)

print(scores)
#select all emplyess(all rows) from  dep 2 only 
#employess 2 to 4 , all dept

all_emp_dep2 = scores[:,1]
print("all employees from dep2",all_emp_dep2)

all_dept_emplyee2_to_4 = scores[1:4,:]
print("all dept for emp 2 to 4",all_dept_emplyee2_to_4)

#reshape
#Convert scores to 1D and back to 2D
print(scores)
#1D
score_1D = scores.reshape(1,-1)
print(score_1D) #12

score_2D = score_1D.reshape(4,3)
print(score_2D) #12


np.save("final_scores.npy",final_score)

load_file=np.load("final_scores.npy")
print(load_file)
print(final_score)







wb.save("analysis_report.xlsx")


#for emp, row in zip(employees, scores):
    #ws.append([emp] + row.tolist())


