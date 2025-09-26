sozluk = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL" :"bir şakaya karşılık cevap",
            "SHEESH":  "onaylamamak",
            "CREEPY" : "korkunç",
            "AGGRO" : "agresifleşmek/sinirlenmek",
            }

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in sozluk.keys():
  print(sozluk[word])
else:
  print("Maalesef bu kelimenin anlamını bilmiyorum")
