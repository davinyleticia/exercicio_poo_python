class ContaBancaria:
    def __init__(self, numero_conta, titular_conta, saldo):
        self.numero_conta = numero_conta
        self.titular_conta = titular_conta
        self.saldo = 0.0

        def depositar(self, valor):
            if valor > 0:
                print(f"Depósito de R${valor} realizado.")
                self.saldo = +valor
            else:
                print("Depósito negado: o valor tem que ser maior que 0.")

        def sacar(self, valor):
            if valor >0:
                if valor <= self.saldo:
                    print(f"Saque de R${valor} realizado com sucesso.")
                    self.saldo = -valor
            else: 
                print("Saque negado: o valor deve ser maior que 0.")
                else:
                    print("Saque negado: saldo insuficiente.")
