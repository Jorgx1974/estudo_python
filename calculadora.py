
num = int(input("digite um numero:"))
num2 = int(input("digite outro numero:"))
op = input("digite a operação (+,-,*,/): ")
if op == "+":
    print(f"{num}+{num2} = {num+num2}")
elif op == "-":
 
 print(f"{num}-{num2} = {num-num2}")
elif op == "0":
    print(f"{num}X{num2} = {num*num2}")
elif op =="/":
    if num2 == 0:
        print("não é possivel dividir por 0")
    else:
     print(f"num/num2={num/num2}")
    