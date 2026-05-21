#Quiz 20-21 2.pdf


#Sual 1
##a = input()
##s = 0
##maxx = 0
##for i in range(len(a)):
##    if a[i:i + 2] == '<>':
##        s += 2
##    if a[i:i + 2] == '<<' or a[i : i + 2] == '>>':
##        if s > maxx:
##            maxx = s
##        s = 0
##    else:
##        if s > maxx:
##            maxx = s
##print(maxx)


#Sual 2

##import random
##def create_matrix(n, m):
##    a = []
##    for i in range(n):
##        a += [[0] * m]
##        for j in range(m):
##            a[i][j] = random.randint(10, 100)
##    return a
##def bubble(a):
##    n = 0
##    for i in a:
##        n += 1
##    for i in range(n - 1):
##        for j in range(n - 1 - i):
##            if a[j] < a[j + 1]:
##                a[j], a[j + 1] = a[j + 1], a[j]
##    return a
##n = int(input())
##m = int(input())
##son = []
##a = create_matrix(n, m)
##for i in range(m):
##    listt = []
##    for j in range(n):
##        listt += [a[j][i]]
##    son += [listt]
##for i in range(len(son)):
##    son[i] = bubble(son[i])
##for row in a:
##    for j in row:
##        print(f'{j:4}', end = '')
##    print()
##b = []
##for i in son:
##    for t in i:
##        b += [t]
##print(bubble(b))



#Sual 3

##def count(a, b):
##    k = 0
##    s = 0
##    for i in range(len(a)):
##        if a[i : i + 2] == ', ':
##            if a[k:i] == b:
##                s += 1
##            k = i + 2
##    if a[k:] == b:
##        s += 1
##    return s
##def my_split(a):
##    k = 0
##    son = []
##    for i in range(len(a)):
##        if a[i : i + 2] == ', ':
##            if not a[k:i] in son:
##                son += [a[k:i]]
##            k = i + 2
##    return son
##metn = "alma, armud, alma, banan, armud, alma"
##qiymetler = {"alma": 2, "armud": 5, "banan": 4}
##listt = my_split(metn)
##analiz = {}
##for i in range(len(listt)):
##    analiz[listt[i]] = {'say': count(metn, listt[i]), 'toplam xerc': count(metn, listt[i]) * qiymetler[listt[i]]}
##s = 0
##for i in analiz:
##    s += analiz[i]['toplam xerc']
##analiz['yekun mebleg'] = s
##print(analiz)


#Sual 4

##def maxx(a):
##    maxx = float('-inf')
##    while a > 0:
##        k = a % 10
##        if k > maxx:
##            maxx = k
##        a = a // 10
##    return maxx
##def mountain_number(a):
##    k = a % 10
##    a = a // 10
##    while a % 10 != maxx(a):
##        if a % 10 > k:
##            k = a % 10
##        else:
##            return 'xeyr'
##        a = a // 10
##    if a % 10 == maxx(a):
##        if a % 10 > k:
##            k = a % 10
##            a = a // 10
##        else:
##            return 'xeyr'
##    if a == 0:
##        return 'xeyr'
##    else:
##        while a > 0:
##            if a % 10 < k:
##                k = a % 10
##                a = a // 10
##            else:
##                return 'xeyr'
##        return 'beli'
##a = int(input())
##print(mountain_number(a))
