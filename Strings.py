#STRING PRACTICE PROGRAM:git add Loops.py Strings.py conditionalstatements.py withoutinbuiltfunctions.py

#LENGTH OF STRING:

# str=input("the string:")
# count=0
# for i in str:
#     print(i)
#     count+=1
# print(count)

# ============================

#REVERSE THE STRING:

# str=input("the string:")
# print(str[::-1])

# ================================

#COUNT THE NUMBER OF VOWELS:

# str=input("the string:")
# count=0
# for i in str:
#     if i in "AEIOUaeiou":
#         count+=1
# print(count)

# ===============================

#COUNT THE NUMMBER OF CONSONANTS:

# str=input("the string:")
# count=0
# for i in str:
#     if i not in "aeiouAEIOU":
#         count+=1
# print(count)

# ====================================

#CHECK WHETHER THE STRING IS PLAINDROME STRINGS:

# str=input("enter the string:")
# rev=str[::-1]
# if rev==str:
#     print("the string is palindrome")
# else:
#     print("the string is not plaindrome")

# =================================

#LOWER TO UPPER CASE

# str=input("enterthe string:")
# print(str.lower())

# =======================================

#COUNT THE NUMBER OF SPACES

# str=input("the string:")
# count=0
# for i in str:
#     if i==" ":
#         count+=1
# print(count)

# ======================================

#CAPITILIZSE FIRST LETTER OF EACH WORD WITH BUILT-IN FUNCTION:

# str=input("the string:")
# print(str.title())

# ===========================================

#CAPITALIZING FIRST LETTER OF A WORD:

# str=input("the string:")
# str1=(str[0:1].upper())      
# str2=(str[1:])
# print(str1+str2)

#===========================================================
#COUNT NUMBER OF VOWELS AND CONSONANTS:

# string=input("name:")
# count1=0
# count2=0
# for ch in string:
#   if ch in "AEIOUaeiou":
#     count1+=1
#   if ch not in "AEIOUaeiou":
#     count2+=1
# print(f"vowles:{count1},consonants:{count2}")

#====================================================================
#REMOVE VOWELS FROM THE STRING:

# str=input("the string:")
# for ch in str:
#     if ch not in "aeiouAEIOU" :
#         print(ch,end=" ")   

#============================================================
#REMOVE CONSONANTS FROM THE STRING:

# str=input("the string:")
# for ch in str:
#     if ch in "aeiouAEIOU" :
#         print(ch,end=" ")  

#=======================================================
#FOR GIVEN CHARACTER, PRINT IT'S ASCII VALUE:

# str=input("the string:")
# string = ord(str)
# print(f"the ASCII value:{string}")

#========================================================
#CHECK IF THE PARTICULAR CHARACTER IS PRESENT IN A GIVEN STRING.
# GIVEN STRING: TEST PROGRAM; INPUT:X; OUTPUT:FALSE

# str=input("the string:")
# character=input("the character:")
# if character in str:
#     print("true")
# else:
#     print("false")

#==================================================
#CHECK WHETHER THE GIVEN STRING IS PALINDROME OR NOT:

# str=input("the string")
# rev=""
# for ch in str:
#     rev=ch+rev
# if rev==str:
#         print(f"this {str} is a palindrome.")
# else:
#         print(f"this {str} not a palindrome.")

            #OR

# s=input("string:")
# rev = ""
# for i in range(len(s)-1, -1, -1):
#     rev = rev + s[i]
# print(rev)
# if rev==str:
#         print(f"this {str} is a palindrome.")
# else:
#         print(f"this {str} not a palindrome.")

#==========================================================

#REMOVE SPECIFIC CHARACTERS FROM STRING:

# def remove(str,sym):
#     for ch in str:
#         if ch not in sym:
#             print(ch,end=" ") 
# remove("amm*a%m/??","%")

#===================================================================
#REVERSE STRING:

# def reverse_words(sentence):
#     sentence.strip("")
#     rev=""
#     for ch in sentence:
#         rev=ch+rev
#     print(rev)
# reverse_words("this is my world ")

#======================================================================

#FIND THE LONEST WORD IN A SENTENCE:

# sen=input("enter sentence:")
# split= sen.split()
# longest=split[0]
# for i in split:

#     if len(i)>len(longest):
#         longest=i           
# print(longest)

#REVERSE ORDER OF WORDS:

# sen=input("enter:")
# split=sen.split()
# rev=""
# for i in split:
#     rev=i+" "+rev
# print(rev)

#==============================================================================
#REVERSE THE LETTERS OF EACH WORD:

# sen=input("enter: ")
# split=sen.split()
# result=[]
# for i in split:
#     word=i[::-1]
#     result.append(word)
# print(result)

#====================================================
#FIND THE NON REPEATING CHARACTER OF A STRING:

str=input("enter:")
for i in str:
    c=str.count("i")
    if c==1:
        print(i)
    
   
    





