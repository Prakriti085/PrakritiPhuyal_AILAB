import pandas as pd
data={
    "name":["prakriti","alice","bob"],
    "score": [99,80,39]
}
df =pd.DataFrame(data)
print(df)
highest_score =df["score"].max()
print("the highest score is",highest_score)

df["passed"]=df["score"]>=50
print("\n Updated dataframe:")
print(df)


passed_count= df["passed"].sum()
print("The number of students passed:",passed_count)
