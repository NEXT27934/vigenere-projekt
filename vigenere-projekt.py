valg = input("Vil du kryptere eller dekryptere? (k/d): ")
tekst = input("Skriv en tekst: ")
noegle = input("Skriv en nøgle: ")

resultat = ""

for i in range(len(tekst)):
    t = ord(tekst[i]) - ord('A')  
    n = ord(noegle[i % len(noegle)]) - ord('A')
    if valg == "k":
        k = (t + n) % 26
    elif valg == "d":
        k = (t - n) % 26
    else:
        print("Ugyldigt valg. Skriv 'k' for kryptering eller 'd' for dekryptering.")
        break
    resultat += chr(k + ord('A'))

if valg == "k":
    print("Krypteret tekst:", resultat)
elif valg == "d":
    print("Dekrypteret tekst:", resultat)
