class ContaBancaria:
    def __init__ (self, titular, saldo):
        self.titular = titular
        self.saldo = saldo


    def depositar(self):
        novoSaldo = float(input("Digite o valor a ser depositado: "))
        novoSaldo += self.saldo
        print(f"O novo saldo é {novoSaldo}")
        return novoSaldo

    def sacar(self):
        novoSaldo = float(input("Digite o valor a ser sacado: "))
        novoSaldo -= self.saldo
        print(f"O novo saldo é {novoSaldo}")
        return novoSaldo

conta1 = ContaBancaria("Lucas", 1518)
conta1.depositar()
conta1.sacar()

    