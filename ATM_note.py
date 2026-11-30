x = int(input("Number of different banknote denominations: "))
y = list(map(int, input("Banknote denominations: ").split()))
z = int(input("Amount of money requsted: "))

def mini_banknote(x,y,z)-> int:
    a = y.sort(reverse=True)
    while z != 0:
        n = 0
        note_no = 0
        for i in range (x):
            if z - a[n] > 0:
                note_no += 1
                z -= a[n]
            elif z - a[n] < 0:
                n = n + 1
            elif z == 0:
                break

    print(note_no)

mini_banknote(x,y,z)