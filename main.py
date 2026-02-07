def square(num):
    return num*num

list1 = [1,2,3,4,5]
list2 = [6,7,8,9,10]

addition = list(map(lambda a,b: a+b,list1,list2))
square1 = map(square,list1)
square2 = map(square,list2)
print("The addition of the two lists is:",addition,"\n")
print("The square of list1 is ",list(square1),"\n","The square of list2 is",list(square2))      
