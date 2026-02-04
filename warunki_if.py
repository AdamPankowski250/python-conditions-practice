#ZADANIA DOTYCZĄCE (IF ELIF ELSE) ORAZ ZNAKÓW WIĘKSZOŚCI I MNIEJSZOŚCI

#Zad.1 Większa liczba
a = int(input("Podaj pierwszą liczbę:"))
b = int(input("Podaj drugą liczbę:"))
if a > b:
    print("Pierwsza liczba jest większa")
elif a < b:
    print("Druga liczba jest większa")
else:
    print("Liczby są równe")

#Zad.2 Temperatura
temperatura = int(input("Podaj temperaturę:"))
if temperatura < 0:
    print("Mróz")
elif temperatura <= 15:
    print("Zimno")
elif temperatura <= 25:
    print("Ciepło")
else:
    print("Gorąco")

#Zad.3 Hasło
Haslo = input("Podaj Haslo:")
if Haslo == "python123":
    print("Dostęp przyznany")
else:
    print("Błędne haslo")

#Zad.4 Parzysta czy nie
liczba = int(input("Podaj liczbę:"))
if liczba % 2 == 0:
    print("Parzysta")
else:
    print("Nieparzysta")

#Zad.5 Egzamin
wynik = int(input("Jaki wynik uzyskałeś na egzaminie?"))
if wynik < 50:
    print("Nie zdałeś")
elif wynik <= 74:
    print("Zdałeś")
elif wynik <=89:
    print("Dobry wynik")
else:
    print("Świetny wynik")

#Zad.6 Logowanie
login = input("Podaj login:")
haslo = input("Podaj haslo:")
if (login == "admin") and (haslo == "1234"):
    print("Zalogowano")
else:
    print("Błąd logowania")
