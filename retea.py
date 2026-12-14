def citeste_retea(nume_fisier):
    try:
        f = open(nume_fisier, "r")
        linii_fisier = f.readlines()
        f.close()
    except FileNotFoundError:
        print("Eroare: Fisierul nu exista.")
        return None

    linii = []
    for l in linii_fisier:
        if l.strip() != "":
            linii.append(l.strip())

    if len(linii) == 0:
        print("Eroare: Fisierul este gol.")
        return None

    p = linii[0].split()
    if len(p) != 2:
        print("Eroare: Prima linie trebuie sa aiba 2 numere (n si m).")
        return None

    try:
        n = int(p[0])
        m = int(p[1])
    except ValueError:
        print("Eroare: n si m trebuie sa fie numere intregi.")
        return None

    if n <= 0 or m < 0 or len(linii) - 1 != m:
        print("Eroare: Numar invalid de noduri sau muchii.")
        return None

    a = []
    for i in range(n):
        rand = []
        for j in range(n):
            rand.append(0)
        a.append(rand)

    for i in range(1, m + 1):
        p = linii[i].split()
        if len(p) != 2:
            print("Eroare: Fiecare muchie trebuie sa aiba 2 noduri.")
            return None

        try:
            u = int(p[0])
            v = int(p[1])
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


def calculeaza_grade(a):
    grade = []
    for i in range(len(a)):
        s = 0
        for j in range(len(a)):
            s = s + a[i][j]
        grade.append(s)
    return grade


def gaseste_vecini(a):
    vecini = {}
    for i in range(len(a)):
        lista = []
        for j in range(len(a)):
            if a[i][j] == 1:
                lista.append(j + 1)
        vecini[i + 1] = lista
    return vecini


def noduri_grad_maxim(grade):
    maxim = max(grade)
    noduri = []
    for i in range(len(grade)):
        if grade[i] == maxim:
            noduri.append(i + 1)
    return maxim, noduri


def noduri_izolate(grade):
    izolate = []
    for i in range(len(grade)):
        if grade[i] == 0:
            izolate.append(i + 1)
    return izolate


a = citeste_retea("retea.txt")

if a is not None:
    print("Matricea de adiacenta:")
    for i in range(len(a)):
        rand_text = ""
        for j in range(len(a)):
            rand_text = rand_text + str(a[i][j]) + " "
        print(rand_text)

    grade = calculeaza_grade(a)
    grade_text = ""
    for g in grade:
        grade_text = grade_text + str(g) + " "
    print("Grade:", grade_text)

    vecini = gaseste_vecini(a)
    print("Vecinii fiecarui nod:")
    for nod in vecini:
        print("Nodul", nod, ":", vecini[nod])

    maxim, noduri_max = noduri_grad_maxim(grade)
    print("Grad maxim:", maxim)
    print("Noduri de grad maxim:", noduri_max)

    izolate = noduri_izolate(grade)
    if len(izolate) == 0:
        print("Noduri izolate: nu exista")
    else:
        print("Noduri izolate:", izolate)