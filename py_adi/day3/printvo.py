# a=input("enter the string:")
# b =set()
# def count_vowels(s):
#     count = 0
#     for char in s:
#         if char.lower() in 'aeiou':
#             count += 1
#             b.add(char)
#     print("")
#     return count

# print ("the vowels in the string are:"   )
# print ("the total no are:",count_vowels(a))
# print(b)


s= "pYthon is a funG languAge"
vowels= "aeiouAEOIU"
count= { char:s.count(char) for char in vowels}
print(count)
