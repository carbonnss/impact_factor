
def leggi_riviste(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:
        f.readline()

        lista_riviste = []
        for line in f:
            campi = line.rstrip().split(',')
            rivista = {'nome': campi[0],
                       'ISSN': campi[1],
                       'IF': campi[5]}
            lista_riviste.append(rivista)

    #print(lista_riviste)
    return lista_riviste

def leggi_calcola_ricercatore(nome_file, l_riviste):

    cognome = nome_file[:-4]
    #print(cognome)
    with open(nome_file, 'r', encoding='utf-8') as f:
        f.readline()

        total_IF = 0
        first_IF = 0
        count_first = 0
        last_IF = 0
        count_last = 0

        for line in f:
            campi = line.rstrip().split('"')
            stringa_autori = campi[1]
            ISSN = campi[2].split(',')[4]
            if ISSN != "":
                for rivista in l_riviste:
                    if rivista['ISSN'] == ISSN:
                        if rivista['IF'] != "N/A":
                            total_IF += float(rivista['IF'])

                            # autore primo
                            lista_autori = stringa_autori.split(', ')
                            #print(lista_autori)
                            cognome_primo = lista_autori[0].split(' ')[0]
                            if cognome_primo == cognome:
                                first_IF += float(rivista['IF'])
                                count_first += 1

                            # autore ultimo
                            cognome_ultimo = lista_autori[-1].split(' ')[0]
                            if cognome_ultimo == cognome:
                                last_IF += float(rivista['IF'])
                                count_last += 1

    print(f"Total IF di ricercatore {cognome}: {total_IF:.2f}")
    print(f"Total IF come primo autore: {first_IF:.2f} ({count_first} pubblicazioni)")
    print(f"Total IF come ultimo autore: {last_IF:.2f} ({count_last} pubblicazioni)")






def main():

    nome = input("> inserisci nome ricercatore: ")
    while nome != "":
        nome = nome + ".csv"
        try:
            lista_riviste = leggi_riviste('journal_IF.csv')
            leggi_calcola_ricercatore(nome, lista_riviste)
            print()
            nome = input("> inserisci nome ricercatore: ")
        except FileNotFoundError:
            print("file non trovato, RIPROVA")
            break




main()
