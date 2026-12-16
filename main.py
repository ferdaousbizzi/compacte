# Compacte - Compresseur de fichiers simple
# Projet 07 - ESIAM

def compresser(texte):
    resultat = ""
    i = 0
    while i < len(texte):
        count = 1
        while i + count < len(texte) and texte[i] == texte[i+count]:
            count += 1
        if count > 1:
            resultat += f"{texte[i]}x{count}"
        else:
            resultat += texte[i]
        i += count
    return resultat

def decompresser(texte_compresse):
    resultat = ""
    i = 0
    while i < len(texte_compresse):
        if i+2 < len(texte_compresse) and texte_compresse[i+1] == 'x' and texte_compresse[i+2].isdigit():
            resultat += texte_compresse[i] * int(texte_compresse[i+2])
            i += 3
        else:
            resultat += texte_compresse[i]
            i += 1
    return resultat

if __name__ == "__main__":
    original = "AAAAABBBCCCCCCCCCDDD"
    compresse = compresser(original)
    print("Original :", original)
    print("Compressé :", compresse)
    print("Décompressé :", decompresser(compresse))
