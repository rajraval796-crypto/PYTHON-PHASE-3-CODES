'''
	words_with_length(length) — returns a list of all the words of length length
	starts_with(char1) — returns a list of all the words that start with char1
	ends_with(char2) — returns a list of all the words that end with char2
	palindromes() — returns a list of all the palindromes in the list
	only(str1) — returns a list of the words that contain only those letters in str1
	avoids(str2) — returns a list of the words that contain none of the letters in str2
'''
# class Wordplay:
#     def __init__(self,l):
#         self.l=l
#     def words_with_length(self,a):
#         li=[]
#         for i in self.l:
#             if len(i)==a:
#                 li.append(i)
#         print(li)

#     def starts_with(self,a):
#         li=[]
#         for i in self.l :
#             if i[0]==a:
#                 li.append(i)
#         print(li)        

#     def ends_with(self,a):
#         li=[]
#         for i in self.l :
#             if i[-1]==a:
#                 li.append(i)
#         print(li)

#     def palindrome(self):
#         li=[]
#         for i in self.l:
#             if i==i[::-1]:
#                 li.append(i)
#         print(li)

#     def only(self,a):
#         o=set(a)
#         li=[]
#         for i in self.l:
#             if set(i)==o:
#                 li.append(i)
#         print(li)

#     def avoids(self,a):
#         li=[]
#         av=set(a)
#         for i in self.l:
#             if set(i).intersection(av)==set():
#                 li.append(i)
#         print(li)

# a=Wordplay(['apple', 'banana', 'find', 'dictionary', 'set', 
#             'tuple', 'list', 'malayalam', 'nayan', 'grind', 'apricot'])

# a.words_with_length(5)
# a.starts_with("a")
# a.ends_with("d")
# a.only("bna")
# a.palindrome()
# a.avoids("amkd")

'''
Stacks and Queues. Write a class SQ that defines a data structure that can behave as both a queue (FIFO) or a stack (LIFO), There are five methods that should be implemented:

1.	make a constructor with a valid parameter  
2.	shift() returns the first element and removes it from the list. Also, use the custom(raise) exception in this method.
3.	unshift() "pushes" a new element to the front or head of the list
4.	push() adds a new element to the end of a list
5.	pop() returns the last element and removes it from the list
6.	remove() returns the maximum element of the list and removes it from the list.
7.	Create the object and call all methods of the SQ class.

'''
'''
class Sq:
    def __init__(self,l):
        self.l=l
    def shift(self):
        a=self.l[0]
        print(a)
        self.l.remove(a)
        print(self.l)
    def unshift(self,a):
        self.l.insert(0,a)
        print(self.l)
    def push(self,a):
        self.l.append(a)
        print(self.l)
    def pop(self):
        print(self.l[-1])
        self.l.pop()
        print(self.l)
    def remove(self):
        a=max(self.l)
        print(a)
        self.l.remove(a)
        print(self.l)

a=Sq([10,20,40])
a.shift()
a.unshift(60)
a.push(70)
a.remove()
'''

# Solution for Question 8
# Write your code below
    
