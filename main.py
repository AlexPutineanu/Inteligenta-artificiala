a=5
b=6
type(a)
print(a*b)
print(a**b)
print(a/b)
print(a//b)
S='Python'
print(S)
print(S[0:6:2])
print(S[0:6:1])
print(S[0:6:3])
print(S[::1])
print(S[::])
print(S[::-2])
user=input()
password=input()
print(f'Salut{user} parola ta este {password}')
contor = len(password)
print(f'Parola ta are {contor} de caractere')
l1 = [4,3.14,'a',True]
print(l1)
l1.append(100)
print(l1)
l1.remove(3.14)
print(l1)
l2 =['c',1,5,1.8,False]
l2.remove('c')
#l2.sort()
print(l2.sort)
e1,e2,*rest = l1
tp1 = ('Alex','also named','Catalin')
s1 = {1,1,4,9}
print(s1)
s1.add(7)
print(s1)
s1.add('PTNByte')
print(s1)
s2 ={2,'2',3,4}
print(s2)
s3 = s1.union(s2)
print(s3)
s4=s1.intersection(s2)
print(s4)
s5=s1.symmetric_difference(s2)
print(s5)
d1= {'Car' : 'new',
    'Color' : 'red',
    'Cheap' : False
}