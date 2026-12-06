CILJNO_LETO = 2030
POLNOLETNOST = 18
ime = input("Kako ti je ime? ")
letnica_rojstva = input("Letnica rojstva: ")
starost = CILJNO_LETO - int(letnica_rojstva)
print(f"Živjo, {ime}! Leta {CILJNO_LETO} boš star {starost} let.")

if starost < POLNOLETNOST:
    print("Takrat še ne boš polnoleten.")
else:
    print("Takrat boš polnoleten.")