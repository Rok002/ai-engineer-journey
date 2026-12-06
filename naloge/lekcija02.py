CILJNO_LETO = 2030
POLNOLETNOST = 18

ime = input("Kako ti je ime? ")

running = True
while running:
    letnica_rojstva = input("Letnica rojstva: ")
    try:
        letnica = int(letnica_rojstva)
        running = False
    except ValueError:
        print("To ni veljavno število.")

starost = CILJNO_LETO - letnica
print(f"Živjo, {ime}! Leta {CILJNO_LETO} boš star {starost} let.")

if starost < POLNOLETNOST:
    print("Takrat še ne boš polnoleten.")
else:
    print("Takrat boš polnoleten.")
