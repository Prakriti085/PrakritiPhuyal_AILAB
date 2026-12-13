import pandas as pd
data={
    "name":["prakriti","subigya","bimala"],
    "age": [20,21,22]
}

df =pd.DataFrame(data)
print(df)
print(df["age"].mean())

