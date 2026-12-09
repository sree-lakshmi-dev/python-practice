#PRINT 1 TO 100:
# i=1
# while i<=100:
#     print(i)
#     i+=1

#====================================

#PRINT FROM 100 TO 1:
# i=100
# while i>=1:
#     print(i)
#     i-=1

#==========================================
# MULTIPLICATION TABLE OF N NUMBER:

# num= int(input("enter the number:"))
# i=1
# while i<=10:
#     print(f"{num}*{i}={num*i}")
#     i+=1

#=========================================
#PRINT ELEMENTS IN THE LIST USING LOOPS:

# list=[1,4,9,16,25,36,49,64,81,100]
# i=0
# while i<len(list):
#     print(list[i])
#     i+=1

#============================================
#SEARCH FOR A NUMBER X IN A TUPLE:

# tup=(1,4,9,16,25,36,49,64,81,100)
# num=int(input("enter the number:"))
# i=0
# while i<len(tup):
#     if tup[i]==num:
#         print("the number is found in the tuple at index",i)
#     i+=1

#=========================================
#sUM OF ELEMENTS IN A LIST:
# num=[10,20,30,40]
# sum=0
# for i in num:
#     sum+=i
# print(sum)

#=======================================
#BREAK CONTROL STATEMENT:

# for i in range(1, 10):
#     if i == 5:
#         break
#     print(i)

#=============================================
#CONTINUE COTROL STATEMNENTS:

# for i in range(11):
#     if i%2==0:
#         continue
#     print(i)

#===============================================

#PRINT THE ELEMENTS OF A LIST USING FOR LOOP:
# list=[1,4,9,16,25,36,49,64,81,100]
# for i in list:
#     print(i)

#=========================================
#SEARCH FOR A NUMBER X IN THIS TUPLE USING THE LOOP:

# tup=(1,4,9,16,25,36,49,64,81,100)
# num=int(input("enter the number:"))
# for i in tup:
#     if tup[i]==num:
#         print("the number found")
#         break
#     i+=1

#===================================
#SUM OF FIRST N NUMBERS:

# sum=0
# n=int(input("the number:"))
# for i in range(1,n+1):
#     sum+=i
# print(sum)

#=====================================
#FACTORIAL OF FIRST N NUMBERS:

# fact=1
# n=int(input("enter the number:"))
# for i in range(1,n+1):
#     fact*=i
# print(fact)

#====================================
#Print numbers from 10 down to 1, then print "Liftoff!" on the final line:

# for i in range(10,0,-1):
#     print(i)
# print("liftoff!!")

#=============================================================
#Sum of First N Numbers: Ask the user for a positive integer n and calculate the sum of all integers from 1 to n using a while loop:

# num=int(input("enter the number:"))
# i=1
# sum=0
# while i<=num:
#     sum+=i
#     i+=1
# print(sum)

#============================================================
#USING WHILE LOOP PRINT ALL THE EVEN NUMBERS:

# i=1
# while i<=50:
#     if i%2==0:
#         print(i)
#     i+=1

#=============================================================

#REVERSE THE STRING USING THE LOOPS:

# str=input("string:")
# for ch in range((len(str)-1),-1,-1):
#     rev= str[ch]
#     print(rev,end=" ")

#=====================================
#TO PRINT ALL THE ELEMENTS IN THE LIST USING LOOP:

# list=[1,2,3,4,5,6]
# for i in list:
#     print(i)

#===================================================

#CHECK PRIME OR NOT:
# n=int(input("number;"))
# if n<=1:
#     print("not prime")
# else:
#     for i in range(2,n):
#         if n%i==0:
#             print("not prime")
#             break
#     else:
#         print("prime")

#======================================================
#ODD OR EVEN WITHOUT THE RELATIONAL OPERATOR:

# a=int(input("a:"))
# print("odd") if a%2 else print("even")

#======================================================
#check
# PRINT NUMBERS FROM 1 TO N:

# def get_number(n):
#     result=[]
#     for i in range(1,n+1):
#         result.append(i)
#     return result
# print(get_number(5))

#======================================================
#SUM OF FIRST N NUMBERS:

# def sum_of_n(n):
#     sum=0
#     for i in range(1,n+1):
#         sum+=i
#     print(sum)

# sum_of_n(3)

#=======================================================
#MULTIPLICATION GENERATOR:

# def multiplication_generator(n):
#     for i in range(0,11):
#         print(f"{n}*{i}={n*i}")

# multiplication_generator(2)

#===============================================
#GET THE EVEN NUMBERS FROM THE 

# def get_even_numbers(nums):   
#      result=[]              
#      for i in nums:
#           if i%2==0:
#             result.append(i)
#      return result
# print(get_even_numbers([10,20,33,30]))

#=================================================
#Factorial of a number:

# def factorial_for(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(f"Factorial:{fact}")
# factorial_for(5)

#=========================================
#COUNT VOWELS IN STRING:

# def count_vowels(text):
#     count=0
#     for ch in text:
#         if ch in "AEIOUaeiou":
#             count+=1
#     print(count)

# count_vowels("ammu")

#===========================================
#FIND MAXIMUMELEMENT IN THE LIST:

# def find_max(num):
#     largest=num[0]
#     for i in num:
#         if i>largest:
#             largest=i
#     print(largest)

# find_max([10,28,21,78])

#================================================

#REVERSE A STRING:

# def reverse_string(str):
#     rev=""
#     for ch in str:
#         rev=ch+rev
#     print(rev)

# reverse_string("ammu")

#=====================================================================
#COUNT THE NUMBER OF NEGATIVE, POSITIVE,ZEROES:

# def count_signs(num):
#     count1=0
#     count2=0
#     count3=0
#     for i in num:
#         if i>0:
#             count1+=1
#         elif i<0:
#             count2+=1
#         else:
#             count3+=1
#     result=(count1,count2,count3)
#     print(tuple(result))

# count_signs([1,0,-1,6])

#==================================================================
#SUM OF SQUARES:

# def sum_of_squares(n):
#     sum=0
#     for i in range(1,n+1):
#         sum+=i*i
#     print(sum)

# sum_of_squares(4)

#====================================================================
#CHECK PRIME OR NOT:

# def is_prime(n):
#     if n<=1:
#         print("false") 
#     for i in range(2,n):
#         if n%i==0:
#             print("false")
#             break
#     else:
#         print("true")
        
# is_prime(7)
#============================================================
#SQUARE EVERY ELEMENT IN THE LIST:

# def square_list(num):                    
#     result=[]
#     for i in num:
#         result.append(i*i)
#     return result
# print(square_list([1,2,3]))

#================================================================
#COUNT HOW MANY TIMES THE TARGET IS APPEARING:

# def count_target(items,target):
#     count=0
#     for i in items:
#         if i==target:
#             count+=1
#     print(count)

# count_target([1,2,1,3,4,2,2],2)

#============================================
#DICISIBLE BY BOTH 3 AND 5:

# def divby_3and_5(limit):
#     result=[]
#     for i in range(1,limit+1):
#         if i%3==0 and i%5==0:       
#             result.append(i)
#     return result       

# print(divby_3and_5(50))

#========================================================
#COUNT FROM N TO 1

# def countdown(n):
#     result=[]
#     i=n
#     while i>=1:
#         result.append(i)
#         i-=1
#     return result

# print(countdown(5))
#===================================================================
#SUM OF DIGITS:
 
# def sumofdig(n):
#     sum=0
#     while n>0:
#         sum+=n%10
#         n=n//10
#     print(sum)

# sumofdig(223)

#========================================================
#REVERSE THE NUMBER:

# def reverseof(n):
#     rev=0
#     while n>0:
#         num=n%10                took help
#         rev=rev*10+num
#         n=n//10
#     print(rev)
# reverseof(123)

#================================================================
#COUNT NUMBER OF DIGITS:

# def count_digits(n):
#     count=0
#     while n>0:
#         num=n%10
#         count+=1
#         n=n//10
        
#     print(count)

# count_digits(0)

#=============================================================================
#PALINDROME CHECK OF NUMBERS:

# def palindrome_check(n):
#     dig=n
#     rev=0
#     while n>0:
#         num=n%10                             
#         rev=rev*10+num
#         n=n//10
    
#     if rev==dig:
#         return True
#     else:
#         return False

# print(palindrome_check(121))

#==============================================================
#FACTORIAL OF A NUMBER USING WHILE:

# def factorial_while(n):
#     fact=1
#     while n>0:
#         fact*=n
#         n-=1
#     return fact
# print(factorial_while(4))

#=====================================================
#SUM OF EVEN NUMBERS USING WHILE:

# def evem_sum(n):
#     sum=0
#     while n>0:
#         if n%2==0:
#             sum+=n
#         n-=1
#     return sum

# print(evem_sum(6)) 

#========================================================================
#CHECK ARMSSTRONG:
# def check_armstrong(n):
#     dig=n
#     sum=0
#     while n>0:
#         num=n%10
#         sum+=num*num*num
#         n=n//10
#     if sum==dig:                                     
#         return True
#     else:
#         return False
# prin(check_armstrong(153))

#=============================================
#POWER CALCULATOR:
     
        
#======================================================
#FIRST POWER OF 2 GREATER THAN N:
                                                    #did not get


#============================================================
#GREATEST COMMON DIVISOR(GCD):

# def find_gcd(a, b):
#     while b != 0:
#         a, b = b, a % b
#     return a
# print(find_gcd(10,16))

                                        #  (OR)
# num1=int(input("num1:")) 
# num2=int(input("num2:"))
# if num1>num2:num1,num2=num2,num1 
# if num1==num2: 
#     print(num1)
# elif num1==1 or num2==1:
#     print(1)
# else: 
#     for fact in range(num1,0,-1): 
#         if num1%fact==0 and num2%fact==0:
#             print(fact)
#             break 


#=====================================================================
#SUM OF ELEMENTS OF LIST UNTIL IT IS NEGATIVE:

# def sum_until_neg(nums):
#     total=0
#     i=0
#     while i<len(nums):
#         if nums[i]<0:
#             break
#         else:
#             total+=nums[i]
#             i+=1
#     return total
# print(sum_until_neg([1,2,3,-4,5]))

#==================================================================
#FIBINOCII NUMBERS:

# def fibi(limit):
#     a=0
#     b=1
#     result=[]
#     while a<limit:
#         a,b=b,a+b
#         result.append(a)
#     return result

# print(fibi(10))

#========================================================================
#DECIMAL TO BINARY STRING CONVERTER:




#==========================================================================
#FIND THE FIRST INDEX OF THE TARGET IN LIST:

def find_first_index(items,target):
    i=0
    while i<len(items):
        if items[i]==target:
            return i
        i+=1
    return -1
print(find_first_index(["a","b","c","a"],"b"))