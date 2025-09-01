meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "MISH": "Expresion chilena para expresar incredulidad",
            "XD": "Carita Riendo",
            "LOL":  "una respuesta a algo gracioso",
            "CRINGE":  "algo raro o embarazoso",
            "ROFL":  "una respuesta a una broma",
            "SHEESH":  "ligera desaprobación",
            "CREEPY":  "aterrador, siniestro",
            "AGGRO": "ponerse agresivo/enojado"
            }

word = input("Escribe una palabra que no entiendas: ").upper()

if word in meme_dict.keys():
    print("El significado de esa palabra es:", meme_dict[word])
else:
    print("Quizás no estamo tan actualizados como creiamos...")
