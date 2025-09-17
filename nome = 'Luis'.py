nome = 'Luis'
print(nome)
print(type(nome))
#Imprimir em minusculo sem alterar o conteúdo
print(nome.lower()) 

nome2 = "Renato"
print(nome2)
print(type(nome2))
print(nome2.lower()) 

#Lista
contatos = []
#contatos[1] = 'Ricardo'
contatos.append( 'Ricardo')
contatos.append( 'Luis')
contatos.append("Renato")

print(type(contatos))
print(contatos)

frutas = ["Pera" , "Uva" , "Morango"]
frutas = frutas + ["Abacaxi" ,"Ovo"]
print(frutas)
print(type(frutas))

frutas[4] = "Kiwi"
print(frutas)

print(f"QTDE de letras de {nome} é {len(nome)}")
print(f"Tamanho 'frutas' é {len(frutas)}")

for f in frutas: 
    print(f)

    #Eliminado elemetos
    frutas.pop(2) #Por posicao
    print(frutas)
    frutas.remove('Uva') #Pelo nome do objeto
    print(frutas)

    #frutas.pop(20)
    #frutas.remove("Ovo")

    #Ordenar em ordem crescente
    frutas.sort()
    print(frutas)

    #Ordem decrescente
    frutas.reverse()
    print(frutas)
    
