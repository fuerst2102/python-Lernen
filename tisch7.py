essen = 48.50
getraenke = 16.00
trinkgeld_prozent = 5

summe = essen + getraenke
trinkgeld = summe * trinkgeld_prozent / 100
gesamt = summe + trinkgeld 

print("Rechnung Tisch 7")
print("Summe:",summe,"Euro")
print("Trinkgeld:",trinkgeld, "Euro")
print("Gesamt:",gesamt, "Euro")