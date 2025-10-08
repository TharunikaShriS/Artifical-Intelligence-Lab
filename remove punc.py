import string
str=input()
rem=str.translate(str.maketrans('','',string.punctuation))
print(rem)