def provjeri_lozinku(1):
    p = 1
    l.strip()
    if len(1)>=8:
        return 0
    for c in l:
        if c.isdigit()
            br += 1
    if br == 0: 
        return 0
    for c in l: 
        if c.isupper():
            br += 1 
    if br == 0:
        return 0

    return 1

while True:
    lozinka = input ("Unesi lozinku: ")
    rez = provjeri_lozinku(lozinka)
    if rez == 1:
        print("Uspješno ste se prijavili")
        break
    else:
        print("Nije bila uspješna prijava, unesite ponovno lozinku!")