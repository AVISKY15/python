# 01-reverse.py
# Topic: Two-pointer swap, Reverse in groups
def reverse(n):
    arr,i,j = list(range(1,n+1)),0,n-1
    while i<j:
        arr[i],arr[j] = arr[j],arr[i]
        i+=1;j-=1
    return arr
input("revers(n)bulids[1..n] and flips it end-to-end. useing two-pointer swap.press Enter  ")
print("reverse(4) = ",reverse(4))
print("reverse(5) = ",reverse(5))
n=int(input("enter list size(try 7 or 9: "))
guess = input("what is reversed("+str(n)+")? ")
input("left and right pointers swap values until they meet in the middle. press Enter  ")
print("reverse("+str(n)+") = ",reverse(n),"your guess:",guess)