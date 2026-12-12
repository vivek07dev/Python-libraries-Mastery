# write CSV file in python using pandas....

# difference  btween CSV and XLSfile formate...

# ...csv file is a simple text file that contains data separated by commas. 
# It is easy to read and write, and it is widely supported by many applications. 
# CSV files are typically used for storing tabular data, such as spreadsheets or databases.

#....XLS file is a binary file format used by Microsoft Excel to store spreadsheet data.


#======Write CSV File=======

import pandas as pd

dis = {"a":[1,2,3,4,5,6],"b":[1,2,3,4,5,6],"c":[1,2,3,4,5,6]}
d = pd.DataFrame(dis)
print(d)
d.to_csv("Text_new.csv",index=False,header=[1,2,3])