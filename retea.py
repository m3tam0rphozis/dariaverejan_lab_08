def citeste_si_construieste(nume_fisier):
    try:
        f = open(nume_fisier, "r")
        linii = f.read().splitlines()
        f.close()
    except FileNotFoundError:
        print("Eroare: Fisierul nu a fost gasit.")
        return None

    date = []
    for l in linii:
        if l.strip() != "":
            date.append(l.strip())

    if len(date) == 0:
        print("Eroare: Fisierul este gol.")
        return None

    try:
        prima = date[0].split()
        if len(prima) != 2:
            print("Eroare: Prima linie trebuie sa contina n si m.")
            return None
        n = int(prima[0])
        m = int(prima[1])
    except ValueError:
        print("Eroare: n si m trebuie sa fie numere intregi.")
        return None

    if n <= 0 or m < 0 or len(date) - 1 != m:
        print("Eroare: Numar invalid de noduri sau muchii.")
        return None

    a = []
    for i in range(n):
        a.append([0] * n)

    for i in range(1, m + 1):
        parti = date[i].split()
        if len(parti) != 2:
            print("Eroare: Fiecare muchie trebuie sa aiba 2 noduri.")
            return None
        try:
            u = int(parti[0])
            v = int(parti[1])
        except ValueError:
            print("Eroare: Nodurile trebuie sa fie numere intregi.")
            return None

        if u < 1 or u > n or v < 1 or v > n:
            print("Eroare: Nod in afara intervalului 1..n.")
            return None
        if u == v:
            print("Eroare: Nu sunt permise bucle.")
            return None
        if a[u - 1][v - 1] == 1:
            print("Eroare: Muchie duplicata.")
            return None

        a[u - 1][v - 1] = 1
        a[v - 1][u - 1] = 1

    return a


def obtine_grade(a):
    grade = []
    for rand in a:
        s = 0
        for val in rand:
            s = s + val
        grade.append(s)
    return grade


def obtine_vecini(a):
    vecini = {}
    for i in range(len(a)):
        lista = []
        for j in range(len(a)):
            if a[i][j] == 1:
                lista.append(j + 1)
        vecini[i + 1] = lista
    return vecini


def obtine_grad_maxim(grade):
    maxim = max(grade)
    noduri = []
    for i in range(len(grade)):
        if grade[i] == maxim:
            noduri.append(i + 1)
    return maxim, noduri


def obtine_izolate(grade):
    izolate = []
    for i in range(len(grade)):
        if grade[i] == 0:
            izolate.append(i + 1)
    return izolate


a = citeste_si_construieste("retea.txt")

if a is not None:
    print("Matricea de adiacenta:")
    for rand in a:
        print(*rand)

    grade = obtine_grade(a)
    print("Grade:", *grade)

    vecini = obtine_vecini(a)
    print("Vecini:")
    for nod in vecini:
        print(nod, "->", vecini[nod])

    maxim, noduri_max = obtine_grad_maxim(grade)
    print("Grad maxim:", maxim)
    print("Noduri de grad maxim:", *noduri_max)

    izolate = obtine_izolate(grade)
    if len(izolate) == 0:
        print("Noduri izolate: nu exista")
    else:
        print("Noduri izolate:", *izolate)