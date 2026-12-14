class Aluno:
    def __init__(self,nome, idade, peso, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso = 0.0
        self.__mensalidade = 0.0

        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso(peso)
        self.set_mensalidade(mensalidade) 

    def get_nome(self): return self.__nome
    def get_idade(self): return self.__idade
    def get_peso(self): return self.__peso
    def get_mensalidade(self): return self.__mensalidade

    def set_nome(self,nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("O nome deve possuir de 2 a 100 carcteres")

    def set_idade(self,idade):
        if (idade) >= 14 and (idade) <= 80:
            self.__idade = idade
        else:
            print("A idade deve ser entre 14 a 80 anos")

    def set_peso(self,peso):
        if (peso) > 0:
            self.__peso = peso
        else:
            print("O peso deve ser maior que 0")

    def set_mensalidade(self,mensalidade):
            if (mensalidade) > 0:
                self.__mensalidade = mensalidade
            else:
                print("A mensalidade deve ser maior que 0")

    def aplicar_desconto(self,percentual):
        self.__mensalidade *= (1-percentual / 100)
        print(f"Desconto aplicado! Novo preço: R$ {self.__mensalidade}")            

    def exibir(self):
            print(f"Nome:{self.__nome}")
            print(f"Idade:{self.__idade} anos")
            print(f"Peso: {self.__peso} kg")
            print(f"Mensalidade: R$ {self.__mensalidade}")   

a1 = Aluno("Rian", 22, 75, 1000)
a1.exibir()      
a1.aplicar_desconto(5)