#Como fariamos para remover as duplicatas SEM, alterar a lista via um comando?

cidades = ["Rio de Janeiro", "Niterói", "São Paulo", "Rio de Janeiro", "Niterói", "Belo Horizonte", "São Paulo", "Rio de Janeiro"]

Cidades_unicas = set(cidades)
#convertera a lista para SET, o que removerá as duplicatas
print (Cidades_unicas)

#Nesta caso fara a primeira conversao para SET e removera as duplidatas e volta para a lista
# Cidades_unicas = list(set(cidades))
