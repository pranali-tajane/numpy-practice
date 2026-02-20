#1D → a line
#2D → a table
#3D → a stack of 2D tables
# like  below stack
#it's like table(10P,5D) per city
#City: Mumbai
#Product   Day1  Day2  Day3  Day4  Day5
#P1        ...
#P2        ...
#P10       ...

#City: Delhi
#Product   Day1  Day2  Day3  Day4  Day5
#P1        ...
#P10       ...

#City: Chennai
#Product   Day1  Day2  Day3  Day4  Day5
#P1        ...
#P10       ...


import numpy as np
from openpyxl import Workbook
##random.randint(low,high,shape)
cities = ["Mumbai", "Delhi", "Chennai"] 
days = ["Day1", "Day2", "Day3", "Day4", "Day5"]
products = [f"P{i+1}" for i in range(10)]
print(cities)
print(days)
print(products)

#Axis 0 = city , Axis 1 = Products , Axis 2 = Days

#sales_data = np.random.randint(50, 200, size=(len(cities), len(products), len(days))) #(3,10,5) 3D array
#np.save("sales_data.npy",sales_data)
sales_data=np.load("sales_data.npy")
print("final sales data",sales_data)

wb = Workbook()
ws = wb.active
ws.title = 'Mumbai Block' # first sheet name

#ws.append([data[0].tolist()]) error , does not work 
#because -
#ws.append() in openpyxl expects a flat list, like:["P1", 120, 130, 140, 150, 160]
#i am passing data[0] #[ [150, 180, 120, 160, 175] ] like this 10 list from fist block , at least pass one data[0][0]

#ws.append([data[0][0].tolist()]) # it's like list inside list , [] pink bracket inside that another list data[0][0].tolist()
#Excel can not append  nested list

#ws.append(data[0][0].tolist()) # works but append only first row from first block, for rest we will need loop, also it starts the row with products column
#Products	Day1	Day2	Day3	Day4	Day5
#182	    138	    167	    143	    147	

mumbai_block = sales_data[0]  #2D numpy array
print(mumbai_block)

ws.append(["mumbai_block"])

ws.append(["Products"] + days)
for product, sale_m in zip(products,mumbai_block): 
    ws.append([product] + sale_m.tolist()) 
   # ws.append([product] + mumbai_block.tolist())  # mumbai_block[sale_m].tolist() ,no need to loop it's zip
   #mumbai_block.tolist() is a list of 10 rows, incorrect ->[product] + [[row1], [row2], ..., [row10]]


ws.append([])
ws.append(["delhi_block"])

delhi_block = sales_data[1]  #one 2d=D table from 3D array (stak of 3 , 2D tables)
print(delhi_block)
ws.append(["Products"] + days)  #excel header
for product, sale_d in zip(products,delhi_block): 
    ws.append([product] + sale_d.tolist()) 

ws.append([])

ws.append(["Chennai_block"])

Chennai_block = sales_data[2]  #2D numpy array
print(Chennai_block)
ws.append(["Products"] + days)
for product, sale_c in zip(products,Chennai_block): 
    ws.append([product] + sale_c.tolist()) 


#Top selling product in each city 
#->Which product sold the MOST in total (across all days) in that city.meaning we need to add the Products row
#-> then it will give 1d array 
#finding max is wrong  , #np.max(mumbai) ,#np.argmax(mumbai)
#P3 sold 199 units on Day 2 → This becomes max
#But maybe P1sold 150 every day → total 750 → Actually better product!

#sum of sales through all days for each product(row) ,operation on 2D array of mumbai_block
mumbai_product_total =mumbai_block.sum(axis=1)
print('mumbai_product_total_mumbai_block_sum',mumbai_product_total)
#mumbai_product_total_mumbai_block_sum-> [720 711 608 593 648 616 680 614 514 595]#1D array like products , both can be mapped now
mumbai_product_total_np =np.sum(mumbai_block,axis=1,dtype=int)
print('mumbai_product_total_np_sum',mumbai_product_total_np)
#mumbai_product_total_np_sum -> [720 711 608 593 648 616 680 614 514 595]

#now find max sales and max sale index from mumbai_product_total
max_sales_mumbai = np.max(mumbai_product_total)
print("max selling product in mumbai_block after summing sales from all days",max_sales_mumbai)

index_max_sales_mumbai = np.argmax(mumbai_product_total)
print("flat_index_top_product_mumbai",index_max_sales_mumbai)

ws.append([])
ws.append(["Top selling product in each city"])
ws.append(["City", "Product" , "Sale"])
ws.append(["mumbai" , products[index_max_sales_mumbai] , max_sales_mumbai])
ws.append([])

#Delhi block
Delhi_product_total =delhi_block.sum(axis=1)
print('mumbai_product_total_delhi_block.sum',Delhi_product_total)

max_sales_delhi = np.max(Delhi_product_total)
print("max selling product in delhi_block after summing sales from all days",max_sales_delhi)

index_max_sales_delhi= np.argmax(Delhi_product_total)
print("flat_index_top_product_delhi",index_max_sales_delhi)


ws.append(["Delhi" , products[index_max_sales_delhi] , max_sales_delhi])
ws.append([])

#Chennai block
Chennai_product_total =Chennai_block.sum(axis=1)
print('mumbai_product_total_Chennai_block.sum',Chennai_product_total)

max_sales_Chennai = np.max(Chennai_product_total)
print("max selling product in chennai_block after summing sales from all days",max_sales_Chennai)

index_max_sales_Chennai = np.argmax(Chennai_product_total)
print("flat_index_top_product_chennai",index_max_sales_Chennai)

ws.append(["Chennai" , products[index_max_sales_Chennai] , max_sales_Chennai])
ws.append([])

#2.Find total sales per day(column) accross all city blocks, means add all cities + all products for each day , o/p 1d array (5,)
#Day1
#Day 1 = mumbai P1..P10 + delhi P1..P10 + chennai P1..P10
##Axis 0 = city , Axis 1 = Products , Axis 2 = Days
total_sales_per_day_across_allcities = np.sum(sales_data, axis=(0,1))
print(total_sales_per_day_across_allcities) #[3925 3615 4165 3922 3964]
print(total_sales_per_day_across_allcities.tolist()) #[3925, 3615, 4165, 3922, 3964]

ws.append(["Total sales per day accros each city"])
ws.append(["total sales"] + days )
ws.append(["total sales"] + total_sales_per_day_across_allcities.tolist() )

#3.Find total sales per product , across all cities , total_sales> 2000
#suppose P1
#mumbai_block[P1 row] + delhi_block[P1 row]  + chennai_block[P1 row]  > 2000

ws.append([])

total_sales_per_product_across_allcities = np.sum(sales_data, axis=(0,2))
print(total_sales_per_product_across_allcities)
ws.append(["Total sales per product accros each city"])
ws.append(["total sales per product"] + products )
ws.append(["total sales per product"] + total_sales_per_product_across_allcities.tolist() )


#Get total sales>2000
(high_idx,) = np.where(total_sales_per_product_across_allcities > 2000)  # high_idx is array([0, 2]) , high_idx, converted tuple into array
print(high_idx,)
ws.append(["Products Total Sales  greater than 2000"])
ws.append(["Product", "Total_Sales"])
for i in high_idx:
    ws.append([products[i], total_sales_per_product_across_allcities[i]])
ws.append([])

#Add festival bonus using broadcasting 
bonus_per_day = np.array([ 100,300,500,700,900])
print(bonus_per_day.shape) #shape (5,) 1D array
#internally python stratches (5,1) to (1,1,5) # 5days , per day bonus
print(sales_data.shape)# shape  (3,10,5) #here also 5 is day

sales_data_with_bonus = sales_data + bonus_per_day
print(sales_data_with_bonus)

#print day wise bonus
ws.append(["Days"] + ["Bonus"] )
for  day, bonus in zip(days,bonus_per_day):
    #ws.append([department] + bonus_score.tolist())
     ws.append([day] + [bonus])
     ws.append([])

#sales  for each city block after bonus

ws.append(["Sales after addding bounus day-wise"])
ws.append(["City","Products"] + days)
for city_index,city_value in enumerate(cities):
    for product_index,product_value in enumerate(products):
        ws.append([city_value,product_value] + sales_data_with_bonus[city_index,product_index].tolist() )


wb.save("Products.xlsx")
#git config --global user.name "pranali-tajane"
# git config --global user.email "pranalitajne274@gmail.com"


#flat index
#index_top_product_mumbai = np.argmax(mumbai_product_total)
#print("flat_index_top_product_mumbai",index_top_product_mumbai)


#idx = np.argmax(mumbai_block)
#row,col = divmod(idx, mumbai_block.shape[1]) #shape 0 - row and 1 is column
#print("Normal_Index_of_maxsales_in_mumbai_block",row,col)





#ws.append(["mumbai" , product[row,col ] , max_sales_mumbai])



#will throw error , as ws.append excepts only one list , tuple , dist ,
#everything must be in  pink braket , in one list
#ws.append(["Best Employee", employees[best_index]],best_avg_score)
#ws.append(["Worst Employee", employees[worst_index]],worst_avg_score)
#correct







 #ws.append([product] + (sales_data[0][0].tolist())) prints same first row , but only prints for P1 TO P3 as sales_data is (3,10,5) , 3 is shortest
#sales_data 
#sales_data[0]- mumbai 
#sales_data[1] - delhi 
#sales_data[2] - chennai

#for i, product in enumerate(products):
#ws.append([product] + sales_data[0][0].tolist()) 
#output - P1  row0,P2  row0,P3  row0,P10 row0
#so we can loop over whole 3D array sales_data but it will loop till 3 ietarater only (3,10,5) always
#why 3 ? because numpy always iterate over AXIS-0
#Axis‑0 → 3 cities , Axis‑1 → 10 products ,Axis‑2 → 5 days
# Axis‑0 is the FIRST slicing level , Axis‑1 is INSIDE axis‑0 ,Axis‑2 is INSIDE axis‑1





