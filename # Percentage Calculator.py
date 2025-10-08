# Percentage Calculator
an = input("How much did you get ? :")
tn = input ("What was the full marks ? :")
try :
    ian = int(an)
    itn = int(tn)
    percentage = ian/itn*100
    if percentage > 100 :
        print("You Can't Get That !")
    else :
        print("You got",percentage,"%")
except :
    print("Error ! Please enter an actual number")
