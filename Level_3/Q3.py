with open("words.txt", "w") as file:
    file.write("Jt Js a lovely day outsJde\n")
    file.write("J am happy to be here\n")
    file.write("LJfe Js beautJful\n")

def JtoI():
    with open("words.txt", "r") as file:
        content = file.read()
    corrected = content.replace("J", "I")
    corrected = corrected.replace("j", "i")
    print(corrected)

JtoI()