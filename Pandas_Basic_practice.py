import pandas as pd
df = pd.read_csv(r"Pandas\Pandas\pandas_practice.csv")
#print(df)

#SECTION 1: DataFrame Basics
#1. Load the CSV file into Pandas and display the first 5 rows.
print("display first 5 rows \n",df.head(5))
#2. Display all column names and data types.
print("display column name \n",df.columns)
print("display column name and data type \n",df.dtypes)
print("display column name and data type in table form \n",df.info())
#3. Set emp_id as the index column.
df.set_index("emp_id",inplace=True)
print("emp_id as index \n",df)
#3. Reset  index column.
df.reset_index("emp_id",inplace=True)
print(df)

#SECTION 2: Indexing & Selecting
#1.Select only name, department, and salary columns.
print("Select only name, department, and salary columns \n",df[['name','department','salary']])
#2.Get first 3 rows using loc and iloc.
print("get first 3 rows using iloc.\n",df.iloc[[0,1,2]]) #iloc is index location 
print("get first 3 rows using loc.\n",df.loc[[0,1,2]]) #loc is lable of index (here it is same 0,1,2) 
#3.Get employee details for emp_id = 105. 

#-> Set emp_id as the index column.
df.set_index("emp_id",inplace=True)
print("emp_id as index \n",df)
print("if empid is index/label \n",df.loc[105])  ## 105 is index /label
#->Reset  index column.
df.reset_index("emp_id",inplace=True)
#print(df)
filt = df['emp_id'] == 105
print("if empid is not index , getting it by filter \n",(df[filt]))

print(df)

#SECTION 3: Filtering Rows
#7. Find all employees in IT department.
filt2 = df['department'] == 'IT'
print("all employees in IT department.\n",df[filt2])
#8. Find employees with salary greater than 100000.
filt3 = df['salary'] > 100000
print("employees with salary greater than 100000.\n",df[filt3])
#9. Find employees in Pune with salary greater than 70000.
filt4 = (df['city'] == 'Pune') & (df["salary"] > 70000)
print("employees in Pune with salary greater than 70000.\n",df[filt4])
#10. Find employees in IT or Finance departments.
filt5 = (df['department'] == 'IT') | (df['department'] == 'Finance')
print(" employees in IT or Finance departments.\n",df[filt5])

#SECTION 4: Sorting
#11. Sort employees by salary in descending order.
df.sort_values(by='salary' , ascending=False)
print("Sort employees by salary in descending order.\n",df.sort_values(by='salary' , ascending=False))
#12. Sort by department and then salary in ascending order.
print("Sort by department and then salary in ascending order.\n",df.sort_values(by=['department' , 'salary'] , ascending=[True , True]))

#SECTION 5: Modifying Columns
#13. Create total_income = salary + bonus.
df['total_income'] = df["salary"] + df['bonus']
print("Create total_income = salary + bonus.\n",df)
#14.Convert all columns to lowercase  Convert all names to uppercase.
df.columns = df.columns.str.lower()
print("Convert all columns to lowercase.\n",df)
#15.Convert all names to uppercase.
df['name'] = [n.upper() for n in df['name']]
print('Convert all names to uppercase.\n', df['name'])
print(df)
#15. Create column experience = 2026 - joining_year.
df['experience'] = 2026 - df['joining_year']
print("Create column experience = 2026 - joining_year.\n",df)

#SECTION 6: apply, map, lambda
#16. Add 10% festival bonus to salary using vectorized operation.
#map is for series
#Correct Way: Vectorized Bonus (Interview Expected) #Add bonus as a new column
df['festival_bonus'] = df["salary"]  +  df["salary"] * 0.1
print(df)
#17. Use apply to classify salary into High, Medium, Low.
#you can use print in below if else block , it will return none then
def salary_classification(salary):
    if salary < 40000:
        return 'Low'
    elif salary > 40000 and  salary < 80000:
        return 'Medium'
    else:
        return "High"

df['salary_classification'] = df["salary"].apply( salary_classification)
print(df)

#df["salary_class"] = df["salary"].apply(lambda s: "Low" if s < 40000 else "Medium" if s < 80000 else "High")


'''
can be solved by numpy
import numpy as np

df["salary_classification"] = np.where(
    df["salary"] < 40000, "Low",
    np.where(df["salary"] < 80000, "Medium", "High")
)
'''

#18. Use lambda to convert city names to lowercase.
#df["city"] = df['city'].map(lambda x : x.str.lower()) ##wrong , error
# because here x is string , mumbai , pune ; str works on series and not string 
#internally 
#for x in df["city"]:
#lambda x: ...
df["city"] = df["city"].map(lambda x: x.lower())
print(df)

#pandas vectorized way 
#df["city"] = df["city"].str.lower()


#SECTION 10: Adding & Removing Rows/Columns
#26. Add a new employee row.
df.loc[len(df)] = {'emp_id':'111'}
#27. Remove employees from HR department.
filt4 = (df["department"] == "HR")
print(df[filt4])
df.drop(index=df[filt4].index,inplace=True)

#28. Drop the bonus column.
df.drop(columns="bonus",inplace=True)
print(df)
print(df.columns)









