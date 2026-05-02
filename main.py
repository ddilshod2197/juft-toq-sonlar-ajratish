def saralash(matn):
    sozlar = matn.split()
    sozlar.sort()
    return ' '.join(sozlar)

matn = input("Matn kiriting: ")
print(saralash(matn))
