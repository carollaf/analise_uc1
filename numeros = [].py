numeros = []
soma_pares = 0
soma_impares = 0
contador_impares = 0

while True:
        n = int(input("Informe o número: "))
        
        numeros.append(n)
        if n == 0:
            break
        print(f"O número total de elementos na lista é: {len(numeros)}")
        soma_pares = 0 
        for i in numeros: 
            if i % 2 == 1: 
                print("Impar")
                soma_impares = soma_impares + i
                contador_impares = contador_impares + 1
            elif i % 2 == 0:
              print("Par")  
              soma_pares = soma_pares + i
        print(f"A soma dos números pares é: {soma_pares}")     
        mediaimpares = soma_impares / contador_impares
        print(f'A média dos impares é {mediaimpares}')
           
        
        
        
        
        


            
   