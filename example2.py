#key value objects
import pandas as pd

calories = {'day1': 420,'day2':380,'day3':390}

myvar = pd.Series(calories)

print(myvar)

#
import pandas as pd

calories = {'Day1': 340,'Day2':450,'Day3':550}

myvar = pd.Series(calories, index = ['Day3','Day2'])

print(myvar)