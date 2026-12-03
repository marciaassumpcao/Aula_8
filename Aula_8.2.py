#Como fariamos para verificar se cada email em tentativas esta em cadastros? Se ele for Email novo cadastre ele
#na variavel casdastrados

cadastrados = {"ana@email.com", "joao@email.com", "maria@email.com"}
tentativas = ["joao@email.com", "pedro@email.com", "ana@email.com", "lucas@email.com"]

print (cadastrados)

# O Contador i ira se tornar cada item/valor dentro de lista tentativas
for i in tentativas:
## como i vai ser um valor em tentativas podemos usa-lo para chegar se este valor esta em cadastrados
    if i in cadastrados:
        print(f"O email {i} já está cadastrado")
else:
    cadastrados.add(i)
    print (f"o email {i} foi cadastrado")
print(cadastrados)