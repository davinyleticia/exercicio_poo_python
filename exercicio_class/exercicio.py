class ContaBancaria:
    def __init__(self, numero_conta, titular_conta):
        self.numero_conta = numero_conta
        self.titular_conta = titular_conta
        self.saldo = 0.0 
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo =+ valor 
            print (f'Valor depositado de R${valor}, realizado com sucesso.')
        
        else:
            print('O valor do depósito deve ser maior que 0')
        
    def sacar(self, valor):
        if valor > 0:
            if self.saldo >= valor:
                self.saldo -= valor
                print(f'Saque de R${valor} realizado com sucesso')
            else: 
                print("saldo insuficiente para realizar o saque")
        else:
            print("O valor do saque deve ser maior que zero.")
            

contaSafira= ContaBancaria(134340, "Safira Plutão")

contaSafira.depositar(250)

contaSafira.sacar(50)

print(contaSafira.saldo)

contaAmetista = ContaBancaria(136199, "Ametista Éris")

contaAmetista.depositar(1000)

contaAmetista.sacar(2000)
        