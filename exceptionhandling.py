# try:
#     l=[1,2,3,4,5]
#     l[6]
# except:
#     print("ERROR")

# try:
#     l=[1,2,3,4,5]
#     l[6]
# except Exception as e:
#     print(e)

# try:
#     l=[1,2,3,4,5]
#     l[6]
# except IndexError:
#     print("INDEX IS OUT OF RANGE PLEASE TAKE IN RANGE")

#------------------------- custom exception-----------------------------------------------------
# class age(Exception):
#     pass
# try:
#     a=15
#     if a<18:
#         raise age(" YOU ARE UNDERAGE")
#     else:
#         print("YOU ARE ELIGIBLE ")
# except age as e:
#     print(e)
class underage(Exception):
    pass
try:
    a=int(input("ENTER YOU AGE:"))
    if a<18:
        raise("YOU ARE UNDERAGE")
    else:
        print("YOU ARE NOT UNDERAGE")
except underage as e:
    print(e)