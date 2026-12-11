#..... DataFrame........

import pandas as pd
l = [1,2,3,4,5,6]

var = pd.DataFrame(l)
print(var)
print(type(var))


# dictionary to DataFrame.....

import pandas as pd
dic = {"a":[1,2,3,4],"b":[5,6,7,8],"c":[9,10,11,12]}
var1 = pd.DataFrame(dic)
print(var1)
print(type(var1))


# check columns and index of DataFrame.....
import pandas as pd
dic = {"a":[1,2,3,4],"b":[5,6,7,8],"c":[9,10,11,12],"l":[1,2,3,4]}
# var1 = pd.DataFrame(dic)
var1 = pd.DataFrame(dic,columns=["a","l"],index=["a","b","c","d"])
print(var1)
print(type(var1))


 #list of list to DataFrame........
import pandas as pd
list_l = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
var2 = pd.DataFrame(list_l)
print(type(var2))
print(var2)

# series to DataFrame........
import pandas as pd
sr = {"s":pd.Series([1,2,3,4]),"r":pd.Series([5,6,7,8])}
var3 = pd.DataFrame(sr)
print(var3)
print(type(var3))