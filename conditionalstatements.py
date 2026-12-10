#PRACTICE PROGRAM OF CONDITIONAL STATEMENTS:

#POSITIVE NEGATIVE AND ZERO CLASIFIER:

# def check_number(n):
#     if n==0:
#         print("the number is zero.")
#     elif n>0:
#         print("the number is positive.")
#     else:
#         print("the number is negative.")

# check_number(-14)

#=============================================================
#EVEN OR ODD AND DIVISIBLE BY 5:

# def classify_even_odd(n):
#     if n%2==0 and n%5==0:
#         print("even and divisble by 5.")
#     elif n%2!=0 and n%5==0:
#         print("odd and divisible by 5")
#     elif n%2==0:
#         print("even")
#     else:
#         print("odd")

# classify_even_odd(25)

#=============================================================
#LARGEST AMONG THREE NUMBERS:

# def largest_number(a,b,c):
#     if a>b and a>c:
#         print(a)
#     elif b>a and b>c:
#         print(b)
#     else:
#         print(c)

# largest_number(14,29,21)

#==============================================
#LEAP YEAR VALIDATOR:

# def is_leap_year(year):
#     if year%400==0:
#         print("true")
#     elif year%4==0:
#         print("true")
#     else:
#         print("false")
# is_leap_year(1900)

#====================================================================
#GRADE CARD CALCULATOR:

# def calculate_grade(marks):
#     if marks>=90 and marks<=100:
#         print("A+")
#     elif marks>=80 and marks<=89:
#         print("A") 
#     elif marks>=70 and marks<=79:
#         print("B") 
#     elif marks>=60 and marks<=69:
#         print("C") 
#     elif marks>=40 and marks<=59:
#         print("D") 
#     else:
#         print("F")

# calculate_grade(29)

#=========================================================
#CHARACTER TYPE IDENTIFIER:

# def identify_char(ch):
#     if ch in "AEIOUaeiou":
#         print("vowel")
#     elif ch in "0123456789":
#         print("digits")
#     elif ch in "!@#$%^&*()_+][]}{?><:;'/.,|\\":
#         print("special character")
#     else:
#         print("consonant")

# identify_char("l")

#=====================================================
#TRIANGLE VALIDITY:

# def triangle_type(a,b,c):
#     if a>0 and b>0 and c>0:
#         if a+b>c or a+c>b or b+c>a:
#             if a==b or b==c or a==c:
#                 print("isosceles")
#             elif a==b==c:
#                 print("equilaterla")
#             else:
#                 prit("scalene")

# triangle_type(5,5,8)

#=============================================================
#ELECTRICITY BILL SLAB CALCULATOR:

# def calculate_bills(units):
#     if units==100:
#         print(units*5)
#     elif 101<=units>=200:
#         print(units*7)
#     else:
#         print(units*10)

# calculate_bills(250)

#================================================
#FIZZBUZZ SINGLE NUMBER EVALUATOR:

# def fizz_buzz(n):
#     if n%3==0 and n%5==0:
#         print("fizzbuzz")
#     elif n%3==0:
#         print("fizz")
#     elif n%5==0:
#         print("buzz")
#     else:
#         print(str(n))

# fizz_buzz(7)

#========================================================
#MENU DRIVEN ARTHMETIC CALCULATOR:

# def calculator(a,b,op):
#     if op=="/" and b==0:
#         print("cannot divide by the zero")
#     elif op not in "*,/,+,-":
#         print("invalid operator")
#     else:
#         print(a,(op),b)

# calculator(2,4,"+")

#====================================================================
#CARTISIAN QUADRANT FINDER:

# def find_quadrant(x,y):
#     if x==0 and y==0:
#         print("origin")
#     elif y==0:
#         print("x-axix")
#     elif x==0:
#         print("axix")
#     elif x>0 and y>0:
#         print("quadI")
#     elif x<0 and y>0:
#         print("quadII")
#     elif x<0 and y<0:
#         print("quadIII")
#     else:
#         print("QUADIV")

# find_quadrant(-4,7)

#===================================================================
#BMI CATEGORY CLASSIFIER:

# def bmi_category(weight_kg,height_m):
#     weight=weight_kg/height_m
#     if weight_kg<=0 or height_m<=0:
#         print("invalid input")
#     elif weight <18.5:
#         print("underweight")
#     elif weight>18.5 or weight<25:
#             print("normal")
#     elif weight>25.5 or weight<30.0:
#             print("overweight")
#     elif weight>=30:
#           print("obese")
# bmi_category(70,1.75)

#==================================================
#SALRY BONUS CALCULATOR:

# def calculate_bonus(salary,years_service):
#     if years_service>10:
#         print((15/100)*salary)
#     elif years_service>6 or years_service<10:
#         print((10/100)*salary)
#     elif years_service>3 or years_service<5:
#         print((5/100)*salary)
#     else:
#         print(salary)

# calculate_bonus(50000,7)

#================================================================
#QUADRATIC EQUATION ROOT CHECKER:

# def root_nature(a,b,c):
#     if a==0:
#         print("not a quadratic equation")
#     d=b**2-4*a*c
#     if d>0:
#         print("real and distinct")
#     elif d==0:
#         print("real and equal")
#     else:
#         print("complex roots")

# root_nature(1,-4,4)

#===========================================================
#MOVIE TICKET PRICING:

# def ticket_price(age,is_weekend):
#     if age<12 and age>=1:
#         print("rs.120")
#     elif age>=12 and age<=59:
#         print("rs.200")
#     elif age>=60:
#         print(150)
#     else:
#         print("invalid age")
#     if is_weekend==True:
#         pass

# ticket_price(0,"false")