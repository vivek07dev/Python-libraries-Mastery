# Arithmetic operations in Pandas

import pandas as pd
var = pd.DataFrame({'A':[1,2,3,4],'B':[5,6,7,8]})


var["C"] = var["A"] + var["B"]
print(var)

# colume ko se data me 20 se jada ya small,,,....

import pandas as pd
var1 = pd.DataFrame({'A':[10,20,30,40],'B':[15,25,35,45]})

var1["python"] = var1["A"]<=20
var1["python_1"] = var1["B"]>=16
print(var1)