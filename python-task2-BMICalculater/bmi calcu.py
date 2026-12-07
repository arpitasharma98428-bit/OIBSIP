try:
 wieght=float(input("enter your wieght(kg) :"))
 feet=int(input("enter your hieght(feet):"))
 inches=int(input("enter your extra inches(if any):"))

# congvert feet & inches into meters
 hieght_in_meters=(feet*0.3048)+(inches*0.0254)
 bmi=wieght/(hieght_in_meters**2)
 print("..BMI RESULT..")
 print(f"your BMI IS :{bmi:.2f}")

 if bmi<18.5:
   
  print("Category:Underwieght")

 elif bmi<25:
    print("Category:Normal wieght")
s
 elif bmi < 30:
    print("Category:Overwieght")

 else:
     print("Category: Obese")

except ValueError:
      print("please enter valid numbers only")

