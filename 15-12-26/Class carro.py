class Carro:
    def __init__(self,marca,modelo,velocidade,consumo_de_combustivel):
        self.__marca = marca
        self.__modelo = modelo
        self.__velocidade = 0
        self.__consumo_de_combustivel = consumo_de_combustivel
      
        self.set_velocidade(velocidade)

    def get_marca(self): return self.__marca
    def get_modelo(self): return self.__modelo
    def get_velocidade(self): return self.__velocidade
    def get_consumo_de_combustivel(self): return self.__consumo_de_combustivel

    def set_velocidade(self,velocidade):
        if velocidade != 0:
            self.__velocidade = velocidade
        else:
            print("VV")

    def acelelar(self,valor):
        if valor >= 0:
            self.__velocidade += valor
        else:("F")

    def freiar(self,valor):
        if valor > 0:
          self.__velocidade -= valor
          if self.__velocidade < 0:
            self.__velocidade = 0
       
    def exibir(self):
        print(f"Marca: {self.get_marca()}")
        print(f"Modelo: {self.get_modelo()}")
        print(f"Velocidade: {self.get_velocidade()}")
        print(f"Consumo de combustivel: {self.get_consumo_de_combustivel()}")

C = Carro("GG", "fg", 30, 10)
C.acelelar(20)      
C.freiar(5)  
C.exibir()
print("-" * 80)

class CarroAutomatico(Carro):
    def __init__(self, marca, modelo, velocidade, consumo_de_combustivel,marcha):
        super().__init__(marca, modelo, velocidade, consumo_de_combustivel)
        self.__marcha = marcha

    def get_marcha(self): return self.__marcha

   