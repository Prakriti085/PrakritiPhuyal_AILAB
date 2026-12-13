shopping_list=["bread","butter","potato"]
shopping_list.append("mango")
shopping_list.remove("potato")
if "bread" in shopping_list:
    print("bread is in the list")
print("The number of items on the list is:", len(shopping_list))
i=1
for n in shopping_list:
    print(i,n)
    i+=1