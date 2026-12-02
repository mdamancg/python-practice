#                            Intermediate Recursion Assignments (Python)

#                                         2
# def reverse_number(n,rev=0):
#     if n==0:
#         return rev
#     digit=n%10
#     rev=rev*10+digit
#     return reverse_number(n//10,rev)
# print(reverse_number(4827))

#                                         3

def palindrome(n):
    if len(n)<=1:
        return True
    if n[0]!=n[-1]:
        return False
    return palindrome(n[1:-1])
print(palindrome("leve"))

#                                        4
def count_char(s,ch):
    if len(s)==0:
        return 0
    if s[0]==ch:
        return 1+count_char(s[1:],ch)
    return count_char(s[1:],ch)
print(count_char("programming","m"))