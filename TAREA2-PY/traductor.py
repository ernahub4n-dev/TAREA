

#Mediante el diccionario codigo_genetico, definimos la correspondencia CODÓN → AMINOÁCIDO.
codigo_genetico = {
    'UUU':'F','UUC':'F','UUA':'L','UUG':'L',
    'CUU':'L','CUC':'L','CUA':'L','CUG':'L',
    'AUU':'I','AUC':'I','AUA':'I','AUG':'M',
    'GUU':'V','GUC':'V','GUA':'V','GUG':'V',
    'UCU':'S','UCC':'S','UCA':'S','UCG':'S',
    'CCU':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACU':'T','ACC':'T','ACA':'T','ACG':'T',
    'GCU':'A','GCC':'A','GCA':'A','GCG':'A',
    'UAU':'Y','UAC':'Y','UAA':'Stop','UAG':'Stop',
    'CAU':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAU':'N','AAC':'N','AAA':'K','AAG':'K',
    'GAU':'D','GAC':'D','GAA':'E','GAG':'E',
    'UGU':'C','UGC':'C','UGA':'Stop','UGG':'W',
    'CGU':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGU':'S','AGC':'S','AGA':'R','AGG':'R',
    'GGU':'G','GGC':'G','GGA':'G','GGG':'G'
}

#Aquí pasamos la secuencia ARN unida como argumento en la función, por ej: #"AUGGCUACUAUGAAG". 
#Hemos previamente extraido dicha secuencia del archivo FASTA en programa_principal.py, y desde allí llamamos a esta función.
def traducir_a_proteinas(secuencia_arn): 
    proteina = ""
    #Recorremos la secuencia ARN de 3 en 3 (codones), y usando el diccionario anterior, traducimos codon a aminoácido.
    for i in range(0, len(secuencia_arn), 3):
        codon = secuencia_arn[i:i+3] 

        if len(codon) < 3:
            break
        if codon in codigo_genetico:
            aminoacido = codigo_genetico[codon]
            if aminoacido == "Stop":
                break
            proteina += aminoacido
        else:
            proteina += "X"
    #Finalmente todos los aminoácidos traducidos se unen en una cadena que representa la proteína traducida.   
    return proteina











