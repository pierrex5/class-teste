class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario
        self.ativo = True
    
    def aumentar_salario(self, percentual):
        aumento = self.salario * (percentual / 100)
        self.salario += aumento
        print(f"Salário aumentado em {percentual}%. Novo salário: R$ {self.salario:.2f}")
        return self.salario
    
    def promover(self, novo_cargo, novo_salario):
        cargo_antigo = self.cargo
        self.cargo = novo_cargo
        self.salario = novo_salario
        print(f"Promovido de {cargo_antigo} para {novo_cargo}")
        print(f"Novo salário: R$ {self.salario:.2f}")
    
    def demitir(self):
        self.ativo = False
        print(f"{self.nome} foi demitido")
    
    def mostrar_dados(self):
        status = "Ativo" if self.ativo else "Inativo"
        print(f"Nome: {self.nome}")
        print(f"Cargo: {self.cargo}")
        print(f"Salário: R$ {self.salario:.2f}")
        print(f"Status: {status}")
        print("-" * 30)

if __name__ == "__main__":
   
    func1 = Funcionario("Maria Santos", "Assistente", 2500)
    func2 = Funcionario("Carlos Oliveira", "Analista", 4000)
    
    print("=== DADOS INICIAIS ===")
    func1.mostrar_dados()
    func2.mostrar_dados()
    
    print("=== AUMENTO DE SALÁRIO ===")
    func1.aumentar_salario(15)
    
    print("=== PROMOÇÃO ===")
    func2.promover("Coordenador", 5500)
    
    print("=== DEMISSÃO ===")
    func1.demitir()
    
    print("=== DADOS FINAIS ===")
    func1.mostrar_dados()
    func2.mostrar_dados()