def salary(PAYE,NHIF,NSSF,NET_SALARY):
   if NET_SALARY >=80000:
         print("high income earner")
         return NET_SALARY-(PAYE+NHIF+NSSF)
   elif 40000>= NET_SALARY <=79999:
         print("middle income earner")
         return NET_SALARY-(PAYE+NHIF+NSSF) 
   else:
         print("low income earner")
         return NET_SALARY-(PAYE+NHIF+NSSF) 
print(salary(8000,1500,1000,80000))  
print(salary(3000,1500,1000,30000))
print(salary(2000,1500,1000,20000))

#grading table
def grade(marks,Grade):
    if marks>=70:
        print("excellent")
        return Grade
    elif marks>=60:
        print("good")
        return Grade
    elif marks>=50:
        print("average")
        return Grade
    elif marks>=40:
        print("below average")
        return  Grade
    else:
        print("fail")
        return Grade
print(grade(72,"A"))
print(grade(62,"B"))
print(grade(50,"C"))
print(grade(45,"D"))
print(grade(30,"E"))    

#age checker
def age_check(birth,current):
     age = current - birth
     if 0 < age  <= 12:
          print("Child")
          print(age)
     if 13 <= age <= 19:
          print("Teenager")
          print(age)
     if 20 <= age <= 59:
          print("Adult")
          print(age)
     if age >= 60:
          print("senior citizen")
          print(ages)
birth = int(input("enter your birth date \n"))

print(age_check(birth,2026))
    #electricity bill calculator
def electricity_bill(units,rate):
        bill = units * rate
        if bill>=10000:
         print("high usage")
        else:
         print("normal usage")
        
        
print(electricity_bill(50,20))
print(electricity_bill(100,25))
print(electricity_bill(150,30))

    #employee overtime pay
def overtime_pay(hours,payrule,remark):
        if hours>40:
            print("overtime applied")
            return hours*1.5*payrule
        else:
            print("no overtime")
            return hours*1.0*payrule
print(overtime_pay(45,200, "overtime applied"))
print(overtime_pay(35,200, "no overtime"))  
    #body mass index(BMI) calculator
def bmi_calculator(weight,height,bmi,category):
        bmi=weight/(height*height)
        if bmi<18.5:
            print("underweight")
            return weight/height
        elif bmi>=18.5 and bmi<=24.9:
            print("Normal")
            return weight/height
        elif bmi>=25 and bmi<=29.9:
            print("overweight")
            return weight/height
        else:
            print("obese")
        return bmi_calculator
print(bmi_calculator(30,3,"bmi","underweight"))
print(bmi_calculator(18.5,2,"bmi","Normal"))
print(bmi_calculator(27,2,"bmi","overweight"))
print(bmi_calculator(35,4,"bmi","obese"))

#examination pass eligibility
def results(sub1,sub2,sub3):
        average_mark = (sub1 + sub2 + sub3)/3
        if average_mark>=50:
            print("pass")
            print("Eligible for Promotion ")
            return average_mark
        else:
            print("fail")
            print("Repeat Required ")
            return average_mark
print(results(65,76,56))
print(results(70,66,78))        
#saving goal checker
def saving(target,saving):
     if saving >= target :
          print("Goal Achieved")
          print("Well Done")
     elif saving < target:
          print("Not Achieved")
          print("Keep Saving")
savings= float(input("Enter Your saving amount \n"))
target = float(input("Enter your target \n"))
print(saving(target,savings))  