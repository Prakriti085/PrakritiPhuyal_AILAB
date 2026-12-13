import math, random
#simulate two 6 sided dice rolls
roll1=random.randint(1,6)
roll2 =random.randint(1,6)

#compute and print outcomes
print(f"Roll 1: {roll1}")
print(f"Roll 2: {roll2}")
total_sum=roll1+roll2
print(f"total_sum : {total_sum}")

# CALCULATE AND PRINT ROOT VALUE
root_val= math.sqrt(total_sum)
print(f"square root :{root_val}")



      
      

