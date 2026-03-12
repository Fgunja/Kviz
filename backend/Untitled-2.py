while True:
 a = int(input("Unesi prvi broj: "))
 b = int(input("Unesi drugi broj:"))
izbor = input ("Unesi neku operaciju koju želiš izvršiti:\na) zbroj\nb} razlka\nc} korjen\nexit za izlaz iz programa\n")
if izbor in "Aa":
    print(f"Zbroj brojeva{a} i {b} je  {a+b}.")
elif izbor in "cC":
   print(f"Razlika broja {a} i {b} je {a+b}.")
elif izbroj in "cC"