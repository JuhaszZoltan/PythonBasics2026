# Kapott program a 03. fejezethez: kiszállítási díj.
FREE_LIMIT: int = 15000
NEAR_FEE: int = 990
FAR_FEE: int = 1690

order_value: int = int(input("A rendelés értéke (Ft): "))
distance_km: float = float(input("Távolság (km): "))
fee: int = 0

if order_value >= FREE_LIMIT:
    fee = 0
elif distance_km <= 5:
    fee = NEAR_FEE
else:
    fee = FAR_FEE

if fee == 0:
    print("A kiszállítás ingyenes.")
else:
    print(f"Kiszállítási díj: {fee} Ft")
print(f"Fizetendő: {order_value + fee} Ft")
