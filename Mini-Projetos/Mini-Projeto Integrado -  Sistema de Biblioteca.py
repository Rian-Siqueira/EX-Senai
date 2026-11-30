class Livro:
    def __init__(self,titulo,autor,isbn,disponivel):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponivel = disponivel

    def descrição(self): 
        print(f"Titulo: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Isbn: {self.isbn}")
        print(f"Disponivel: {self.disponivel}")
       
   
    def devolver(self):
        if  self.disponivel == False:
            self.disponivel = True
            print(f"Livro {self.titulo } foi Devolvido")
        else:
            print(f"O livro {self.titulo} já está na biblioteca")
    
    def emprestar(self):
        if self.disponivel == True:
            self.disponivel = False
            print(f"O Livro {self.titulo} Foi emprestado")
        else:
            print(f"Indisponível: o livro '{self.titulo}' já está emprestado.")
            
class Usuario:
    def __init__(self,nome,matricula):
        self.nome = nome
        self.matricula = matricula
        self.limite = 1
        self.emprestados = []
    
    def pegar_livro(self,livro):
        if len(self.emprestados) < self.limite:
            livro.emprestar()
            self.emprestados.append(livro) 
        else:
            print(f"{self.nome} Atigiu o limite de livros")  

class Aluno(Usuario):
    def __init__(self, nome, matricula):
        super().__init__(nome, matricula)
        self.limite = 1

    def pegar_livro(self, livro):
        if len(self.emprestados) < self.limite:
         return super().pegar_livro(livro)
        else:
            print(f"O aluno {self.nome} atingiu o limite de livros emprestados")
     
class Professor(Usuario):
   def __init__(self, nome, matricula):
       super().__init__(nome, matricula)
       self.limite = 5

   def pegar_livro(self, livro):
         if len(self.emprestados) < self.limite:
          return super().pegar_livro(livro)
         else:
             print(f"O professor {self.nome} atingiu o limite de livros emprestados")


L1 = Livro("Tudo e Rio", "Carla Madeira", 302, False)
L2 = Livro("L2", "A2", 304, True)
L3 = Livro("L3", "A3", 301, True)
A1 = Aluno("Rian", 67)
P1 = Professor("J", 76)


L1.devolver()
A1.pegar_livro(L1)
A1.pegar_livro(L2)
P1.pegar_livro(L2)
P1.pegar_livro(L1)