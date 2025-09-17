contatos = []

nome = 'Luis'

nome = ' Claudio'

print(nome)

contatos.append(nome)
contatos.append("Feliciano")
#Adicona ao final

#Adicona na posicao e 
#desloca os demais 
contatos.insert(0, "Paula")
print(contatos)

contatos.insert(99, "André")

print(contatos[1])
contatos[10] = "Fernanda"

for i in contatos:
    print(i)

contatos.append(20)
contatos.append(4.5)

print(contatos)

contatos.append(["Renato", 20])
print(contatos)