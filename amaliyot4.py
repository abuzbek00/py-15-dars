amal = input("Tannlovni kiriting: +, -, *, / : ")
a = float(input("1-sonni kiriting: "))
b = float(input("2-sonni kiriting: "))
if amal == "+":
    natija = a + b
    print(f"{a} + {b} = {natija}")
elif amal == "-":
    natija = a - b
    print(f"{a} - {b} = {natija}")
elif amal == "*":
    natija = a * b
    print(f"{a} * {b} = {natija}")
elif amal == "/":
    natija = a / b
    print(f"{a} / {b} = {natija}")