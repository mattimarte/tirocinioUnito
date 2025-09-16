# COMBINATORE DI DISTURBI
# Partendo dal prototipo di 2 disturbi, ne crea uno combinato in un file pronto per CoCoS

import sys
import os

# Classe che rappresenta una proprietà tipica
class Property :
    name = ""
    prob = 0.0

    def __init__(self, name, prob):
        self.name = name
        self.prob = prob

# Classe per lettura del file di un disturbo
class ReaderFileProperty :

    #Ritorna la lista delle proprietà tipiche dal file indicato
    def getProperties(self, path_file) :    
        prop_list = []

        #Lettura file
        with open(path_file) as f:
            self.input_lines = f.readlines()
        
        #Inserimento proprietà tipiche
        for p in self.input_lines:
            prop = p.split(':')
            prob = float(prop[1].strip())
            x = Property(prop[0], round(prob,2))
            prop_list.append(x)
        return prop_list

# Funzione scrittura file di input per COCOS
def writeFile_COCOS(head, modifier, head_prop, modifier_prop):
    f = open("prototipi/"+ head + "&" + modifier, "w")
    f.write("#Title composizione\n")
    f.write("Title : " + head + "-" + modifier + "\n\n")
    f.write("#Concetto Principale\n")
    f.write("Head Concept Name : " + head + "\n\n")
    f.write("#Concetto Modificatore\n")
    f.write("Modifier Concept Name : " + modifier + "\n\n")
    
    #Proprietà Dure - lettura dai file nella cartella disorders
    a = open("../Creazione dei prototipi/disorders_for_cocos/" + head + ".txt", "r")
    for p in a :
        f.write("head, " + p)
    f.write("\n\n")
    
    a = open("../Creazione dei prototipi/disorders_for_cocos/" + modifier + ".txt", "r")
    for p in a :
        f.write("modifier, " + p)
    f.write("\n\n")
    
    #Properietà Deboli
    for i in range(len(modifier_prop)) :
        f.write("T(modifier), " + modifier_prop[i].name + ", " + str(modifier_prop[i].prob) + "\n")
    f.write("\n")

    for i in range(len(head_prop)) :
       f.write("T(head), " + head_prop[i].name + ", " + str(head_prop[i].prob) + "\n")
    f.write("\n")
    f.close()

#Main : lettura generi da associare creativamente tramite argomento di linea di comando, lettura proprietà dai file, scrittura file per COCOS
if __name__ == '__main__' :
    head = ""
    modifier = ""
    print("inizio CombinatoreGeneri")

    directory = '../Creazione dei prototipi/disorders_for_cocos/'
    # Ottieni la lista dei file JSON
    file_list = [file for file in os.listdir(directory) ]
    for file in file_list:
        for file2 in file_list:
            if file != file2:
                f = ReaderFileProperty()
                file=file.replace(".txt","")
                file2=file2.replace(".txt","")
                head_prop = f.getProperties('../Creazione dei prototipi/disorders_for_cocos/' + file + '.txt')
                modifier_prop = f.getProperties('../Creazione dei prototipi/disorders_for_cocos/' + file2 + '.txt')
                writeFile_COCOS(file, file2, head_prop, modifier_prop)


