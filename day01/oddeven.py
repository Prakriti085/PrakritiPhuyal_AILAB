list =[1,2,3,4,5]
evenc=0
oddc=0
def check_even_odd(n):
  if n%2==0:
    return "even"
  else:
   return "odd"
for n in list:
  result = check_even_odd(n) 

  if result =="even":
    evenc+=1
  else:
    oddc+=1

print("number of even",evenc)
print("number of odd",oddc)


  
