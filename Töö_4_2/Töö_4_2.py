from random import *

katse = 1

sonad = [
    "kaart", "kassi", "koerad", "paat", "laud", 
    "tool", "maja", "kool", "raamat", "lill",
    "pilve", "tuule", "sügis", "kevad", "talve",
    "suvel", "põder", "karud", "rebas", "jänes"]

vastus = sonad[randint(0, len(sonad))]
tähed = list(vastus.lower())
pikkus = len(vastus)

print(f"Salasõna: {'-' * len(vastus)} ({7 - katse} katset) sõna on {len(vastus)} tähte pikk")

while katse <= 6:
    koma = input(f"{katse}. katse => ").lower()
    koma_tähed = list(koma)
    
    if len(koma_tähed) != len(tähed):
        print(f"Sõna peab olema {len(tähed)} tähte pikk!")
        katse += 1
        continue

    tulemus = []
    valed_tähed = []

    for i in range(len(tähed)):
        if koma_tähed[i] == tähed[i]:
            tulemus.append(koma_tähed[i])
        else:
            tulemus.append("*")
            valed_tähed.append(koma_tähed[i])

    print("Tulemus:", "".join(tulemus))
    print("Valed tähed:", ", ".join(valed_tähed))

    if koma == vastus:
        print("Õige! Sa võitsid!")
        break
        
    katse += 1
else:
    print(f"Katsed otsas! Õige sõna oli: {vastus}")