xonalar = {
     "Oddiy": 30,
     "Lyuks": 60,
     "Prezident":120,   
}
balans = 300

def menyu():
    print("===== MEHMONXANA =====")
    print("1. Xonalar")
    print("2. Bron qiliw")
    print("3. Shigiw")
    
def xonalardi_korsetiw():
    print("\nXONA TURLERI:")
    for xana, baha in xonalar.items():
        print(f"{xana} - {baha} $")


def bahani_esaplaw(xana):
    try:
        keshe = int(input("Neshe keshe qalasiz? "))
        if keshe <= 0:
            print("Qate! Keshe sanin duris kiriting.")
            return None
        ulıwma = xonalar[xana] * keshe
        print(f"Ulıwma baha: {ulıwma} $")
        return ulıwma

    except ValueError:
        print("Tek san kiriting!")
        return None      


def bron_qiliw():
    global balans

    xana = input("Xona turin tanlang: ").strip().capitalize()

    if xana not in xonalar:
        print("Bunday xona joq!")
        return

    baha = bahani_esaplaw(xana)

    if baha is None:
        return
    if baha is None:
        return

    if balans >= baha:
        balans -= baha
        print("Xona bron qilindi!")
        print(f"Qalgan balans: {balans} $")
    else:
        print("Mablag jetkilikli emes!")


def mehmonxana():
    while True:
        menyu()
        tanlaw = input("Tanlawdi kiriting: ")
        if tanlaw == "1":
            xonalardi_korsetiw()
        elif tanlaw == "2":
            bron_qiliw()
        elif tanlaw == "3":
            print("Xayr!")
            break


mehmonxana()