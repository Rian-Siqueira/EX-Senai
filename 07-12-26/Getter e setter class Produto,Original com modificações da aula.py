from datetime import date

class Produto:
    def __init__(self, nome, preço, estoque):
        self.__nome = nome
        self.__preço = preço
        self.__estoque = estoque

    def get_nome(self):
        return self.__nome

    def get_preço(self):
        return self.__preço

    def get_estoque(self):
        return self.__estoque

    def set_preço(self,valor):
          if valor >= 0:
              self.__preço = valor
          else:
              print("Preço não poder ser negativo. Operação ignorado")   
    
    def set_estoque(self,Vestoq):
        if Vestoq >= 0:
            self.__estoque = Vestoq
        else:
            print("Estoque não pode ser negativo. Operação ignorado")
    
    def set_nome(self,nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("O nome deve possuir de 2 a 100 Caracteres")
    
    def exibir(self):
        print(f"Nome: {self.__nome}")
        print(f"Preço: {self.__preço}")
        print(f"Estoque: {self.__estoque}")

class ProdutoPerecivel(Produto): # herda de Produto
    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade =  data_validade

    def get_data_validade(self):
        return self.__validade

    def set_data_validade(self, data):
        if isinstance(data, date):  # Valida o tipo   data = date true  12 = int true  
            self.__validade = data
        else:
            print("data_validade deve ser um objeto date(aaaa,mm,dd)")    

    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self):
            super().exibir()
            print(f"Validade: {self.__validade}")
            if self.esta_vencido():
                print("PRODUTO VENCIDO!")
            else:
                print("Produto dentro do prazo")

class ProdutoEletronico(Produto):
    def __init__(self, nome, preço,estoque, meses):
        super().__init__(nome, preço,estoque)
        self.__garantia_meses = 0
        self.set_garantia_meses(meses)
    
    def get_garantia_meses(self):
        return self.__garantia_meses

    def set_garantia_meses(self,meses):
        if meses >= 0:
           self.__garantia_meses = meses
        else:
           print("A garantia em meses não pode ser negativa. Operação ignorada")
           
    def exibir(self):
        super().exibir()
        print(f"Garantia {self.get_garantia_meses()} meses")

class ProdutoDigital(Produto):
  def __init__(self, nome, preço, estoque,tamanho_mb,formato):
      super().__init__(nome, preço, estoque)
      self.__tamanho_mb = 0
      self.__formato = ""
      
      self.set_tamanho_mb(tamanho_mb)
      self.set_formato(formato) 
       
  def get_tamanho_mb(self):
      return self.__tamanho_mb  
  
  def get_formato(self):
      return self.__formato  

  def set_tamanho_mb(self,tamanho_mb):
      if tamanho_mb > 0:
          self.__tamanho_mb = tamanho_mb
      else:
        print("O tamanho tem que ser maior que 0")

  def set_formato(self,formato):
       if formato == "PDF":
           self.__formato = formato
       else:
           print("O formato deve ser PDF ")

  def exibir(self):
     super().exibir()
     print(f"Tamanho: {self.get_tamanho_mb()} Mb")           
     print(f"Formato: {self.get_formato()}")


pp1 = ProdutoPerecivel("Macarrão", 55, 10, date(2026,10,20))
pp2 = ProdutoEletronico("ff", 222, 25, 5)
pp3 = ProdutoDigital("fone", 23, 5, 100, "PDF")
pp1.exibir()
print("-" * 80)
pp2.exibir()
print("-" * 80)
pp3.exibir()
