def citeste_retea(nume_fisier):
    try:
        f = open(nume_fisier, "r")
        linii = [l.strip() for l in f if l.strip() != ""]
        f.close()
    except FileNotFoundError:
        print("Eroare: Fisierul nu exista.")
        return None

    try:
        n, m = map(int, linii[0].split())
        if n <= 0 or m < 0 or len(linii) - 1 != m:
            print("Eroare: Numar invalid de noduri sau muchii.")
            return None

        a = []
        for i in range(n):
            a.append([0] * n)

        for i in range(1, m + 1):
            u, v = map(int, linii[i].split())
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
    except (ValueError, IndexError):
        print("Eroare: Date invalide in fisier.")
        return None


def calculeaza_grade(a):
    grade = []
    for rand in a:
        grade.append(sum(rand))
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
    for rand in a:
        print(*rand)

    grade = calculeaza_grade(a)
    print("Grade:", *grade)

    vecini = gaseste_vecini(a)
    print("Vecini:", vecini)

    maxim, noduri_max = noduri_grad_maxim(grade)
    print("Grad maxim:", maxim, "| Noduri:", *noduri_max)

    izolate = noduri_izolate(grade)
    print("Noduri izolate:", izolate if izolate else "nu exista")