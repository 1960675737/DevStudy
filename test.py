import copy
import  itertools
import math

if __name__ == '__main__':

    items = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
    scene = [
        [2, 2, 3],
        [1, 3, 3]
    ]
    num1, num2, num3 = scene
    res = []
    c72 = math.factorial(7) / (math.factorial(2) * math.factorial(5))
    c52 = math.factorial(5) / (math.factorial(2) * math.factorial(3))
    print(c72*c52)
    for item in itertools.combinations(items, num1):
        temp = []
        temp.append(item)
        remaining = [i for i in items if i not in item]
        for item2 in itertools.combinations(remaining, num2):
            temp.append(item2)
            remaining2 = [i for i in remaining if i not in item2]
            temp.append(tuple(remaining2))
            res.append(copy.deepcopy(temp))
            temp.pop()
            temp.pop()
    print(len(res))
    print(res)







