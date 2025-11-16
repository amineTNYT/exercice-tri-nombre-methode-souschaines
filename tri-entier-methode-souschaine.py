# methode 1
def tri(n):
    ch = str(n)
    ch2 = ch
    changed = True
    while changed:
        changed = False
        for i in range(len(ch2)-1):
            if ch2[i] > ch2[i+1]:
                ch2 = ch2[:i] + ch2[i+1] + ch2[i] + ch2[i+2:]
                changed = True
    return ch2

n = int(input("donner nombre: "))
while n <= 0:
    n = int(input("donner nombre: "))

x = tri(n)
print("le nombre trié:", x)


#methode 2 
def tri(n):
    ch = str(n)
    ch2 = ch
    
    for i in range(len(ch2)):
        for j in range(i + 1, len(ch2)):
            if ch2[i] > ch2[j]:
                # Échanger les caractères i et j
                ch2 = ch2[:i] + ch2[j] + ch2[i+1:j] + ch2[i] + ch2[j+1:]
    
    return ch2

n = int(input("donner nombre: "))
while n <= 0:
    n = int(input("donner nombre: "))

x = tri(n)
print("le nombre trié:", x)

#crée par amine
#github: amineTNYT
