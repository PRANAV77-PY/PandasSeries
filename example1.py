import pandas as pd

mydataset = {
    'cars':['BMW','Volvo','Ford'],
    'passing':[3,7,2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)

#checking version pandas
import pandas as pd

print(pd.__version__)