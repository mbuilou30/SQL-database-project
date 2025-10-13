# all the libraries needed for this data project

import matplotlib.pyplot as plt # needed for plotting and graphs
import seaborn as sns           # makes the graphs look stylish and nice
import numpy as num             # for statistics
import pandas as pd             # needed for importing csv files
import os                       # operating system 


# loaded the file insurance csv
df = pd.read_csv("C:/Users/Marveil/Downloads/archive/insurance.csv") 



 #checking smokers older than 30 
smokers = df[(df['smoker'] == 'yes') & (df['age'] > 30)]
print(smokers)


 #average insurance charges in a region 
filtered_df = df[df['age']>= 32] 
avg_charges = df.groupby("region")["charges"].mean()   
print(avg_charges) 



#Bar graph of details 
avg_charges.plot(kind = 'bar', color = 'blue')
plt.title("Average Insurance Charges by Region (Age>= 32)")
plt.ylabel("Average Charges")
plt.xlabel("Region")
plt.show()
