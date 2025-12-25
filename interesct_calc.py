initialmoney = 0
interestrate = 0
time = 0

while True:
    initialmoney = float(input("Input your money: "))
    if initialmoney < 0:
        print("Principle can't be less than or equal zero")
    else:
        break

while True:
    interestrate = float(input("Input your rate: "))
    if interestrate < 0:
        print("Rate can't be less than or equal zero")
    else:
        break

while True:
    time = float(input("Input your time: "))
    if time < 0:
        print("Time can't be less than or equal zero")
    else:
        break

finalamount = initialmoney * pow((1 + interestrate / 100), time)

print(f"Balance after {time} year/s: ${finalamount:.2f}")

end = input("Press any key to end process")
print ("*END*")