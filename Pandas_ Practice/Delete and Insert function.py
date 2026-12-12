# Delete and Insert function in Pandas.......

#====== Insert function in Pandas====

# import pandas as pd
# var = pd.DataFrame({"A": [1,2,3,4,5], "B": [9, 8,7,6,5]})
# print(var)

# var.insert(1, "python", var["A"] )
# print(var)

# new column ko insert kara sakte hai aur data ko copy kar sakte hai ya new data ko insert kara sakte hai
# import pandas as pd
# var1 = pd.DataFrame({"A": [1,2,3,4,5], "B": [9, 8,7,6,5]})
# var1["python_12"] = var1["A"][:3]
# print(var1)

#====== Delete function in Pandas====
import pandas as pd
var2 = pd.DataFrame({"A": [1,2,3,4,5],"B":[9,8,7,6,5], "C": [11,12,13,14,15]})
print(var2)

# Delete a column
# var2=var2.pop("B")
# print(var2)

del var2["C"]
print(var2)



