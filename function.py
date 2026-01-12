def subtraction(a,b):
    return a-b
print(subtraction(20,8))
#multiplication
def multiply(a,b):
    return a*b
print(multiply(4,5))
#divission
def division (a,b):
    if b==0:
        return "division byh zero not allowed "
    return a/b
print(division(15,3))
#calculate area
def area_rectangle(length,width):
    return length*width
print (area_rectangle(12,4))
#area of circle
def area_circle(radius):
    pi =3.142
    return pi*radius*radius
print(area_circle(7))
#simple interest
def simple_interest(principal,rate,time):
    return(principal*rate*time)/100
print(simple_interest(10000,5,2))
#average of numbers
def average(a,b,c):
     return(a+b+c)/3 
print(average(12,4,6))
#evenor odd 
def check_even_odd(number): 
 if number % 2 == 0: 
  return "Even" 
 else: 
  return "Odd" 
print(check_even_odd(17)) 
#power of number
def power(base, exponent): 
 return base ** exponent 
print(power(4, 7)) 