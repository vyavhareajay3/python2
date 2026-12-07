# # # #print sum of first 10 even numbers
# # # n=20
# # # sum=0
# # # for i in range(0,n+1,2):
# # #     sum=sum+i
# # # print(sum)

# # #accept two values S and N. print square of first N number starting from S

# # s=int(input("Enter the number : "))
# # n=int(input("enter the number : "))
# # for i in range (s,n+1):
# #     print("square of ",i,"is",i*i)


# #Revers the accepted string
# def reverse_string(text):
#     return "".join(reversed(text))

# # Example usage:
# user_input = input("Enter a string: ")
# print("Reversed:", reverse_string(user_input))


#accept sentence from user and count the vowel

# def count_vowels(sentence):
#     vowels = "aeiouAEIOU"
#     return sum(1 for char in sentence if char in vowels)

# user_input = input("Enter a sentence: ")
# vowel_count = count_vowels(user_input)
# print(f"Number of vowels: {vowel_count}")


#remove duplicate from list
# l=[1,2,3,1,4]
# n=[]
# for i in range (0,len(l)):
#     is_dup=False
#     for j in range (0,len(n)):
#         if(l[i]==n[j]):
#             is_dup=True
#             break
#     if not is_dup:
#         n.append(l[i])
# print(n)
   
#revers the list
# l=[10,20,30,40,50]
# l.reverse()
# print(l)


#pint following pattern 
# *
# **
# ***
# for i in range(1, 5):

#     print("*" * i)


#paramide
# rows=4
# for i in range(1, rows + 1):
    
#     spaces = " " * (rows - i)
    

#     stars = "*" * (2 * i - 1)
    

#     print(spaces + stars)



