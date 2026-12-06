running = True
while running:

    ure_na_dan = input("Koliko ur na dan se učiš? ")

    try:
        ure = int(ure_na_dan)

        if ure < 0 or ure > 24:
            print("Izberi vrednost med 0 in 24")

        else:
            running = False

    except ValueError:
        print("To ni veljaven podatek.")
    
ure_na_teden = ure * 7
print(f"To je {ure_na_teden} ur na teden.")