#2
#input = int(input("Sisesta number: "))
#while input >= 1:
   # print("Print", input, "korda.")
    #input = input - 1
   
#3
input2 = int(input("sisesta number"))
i = 1
multiplier = 0
while input2 >= i:
    print("Number: ", i)
    multiplier = multiplier + 1
    i = i + multiplier
#4
input3 = int(input("Sisesta number"))
ii = 0
even = 0
odd = 0
while ii < input3:
    ii = ii + 1
    if ii % 2:
        print("Number: ", ii, "Odd")
        odd = odd + 1
    else:
        print("Number: ", ii, "Even")
        even = even + 1
print("Amount of even numbers: ", even)
print("Amount of odd numbers: ", odd)
#5

input4 = int(input("#4/ Sisesta number: "))
iii = 0
while iii <= input4:
    if "3" in str(iii):
        iii = iii + 1
        continue
    print(iii)
    iii = iii + 1
