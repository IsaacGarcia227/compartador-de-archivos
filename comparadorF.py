import sys

def compara_archivo(dir_archivo1, dir_archivo2):

    try:
        with open(dir_archivo1, "r", encoding="utf-8") as file1, open(dir_archivo2, "r", encoding="utf-8") as file2:
            contenido1 = file1.read()
            contenido2 = file2.read()

        if contenido1 == contenido2:
            print("ambos textos son iguales")
        
        else: 
            print("Diferencia en contenido de textos")
            
            longitud_s = min(len(contenido1), len(contenido2))
            diferencia = False

            for i in range(longitud_s):
                if contenido1[i] != contenido2[i]:
                    diferencia = True
                    print (f"El error se encuentra en el caracter: {i+1} ") 

            if diferencia == False:
                print (f"El error se encuentra en el caracter: {longitud_s +1} ") 

    except FileNotFoundError:
        print(f" Error: El archivo '{dir_archivo1, dir_archivo2}' no existe.")



d_archivo1 = sys.argv[1]
d_archivo2 = sys.argv[2]
compara_archivo(d_archivo1, d_archivo2)

