###
# Klasa BankAccount (konto bankowe) i jej użycie
#
# Obiekt: konto bankowe
# Stany (pola): numer konta (26 cyfr), saldo
# Zachowania (metody): wpłata, wypłata, wyświetlenie informacji o koncie
#
class BankAccount:
    def __init__(self, number):
        # spacje usuwamy, zostaje 26 cyfr
        self.number = number.replace(' ', '')
        self.balance = 0   # saldo początkowe wynosi 0 zł

    # wpłata dowolnej kwoty
    def deposit(self, amount):
        self.balance = round(self.balance + amount, 2)   # round chroni przed błędami zaokrągleń

    # wypłata - tylko jeśli kwota nie przekracza salda
    def withdraw(self, amount):
        if amount > self.balance:
            print('Insufficient funds on the account')
        else:
            self.balance = round(self.balance - amount, 2)

    # wypisuje numer konta w grupach (2 cyfry, potem po 4) i saldo z przecinkiem
    def show_info(self):
        n = self.number
        # n[2:6] to cyfry od indeksu 2 do 5 itd. (wycinek tekstu)
        formatted = f'{n[:2]} {n[2:6]} {n[6:10]} {n[10:14]} {n[14:18]} {n[18:22]} {n[22:26]}'
        # :.2f daje dwa miejsca po kropce, replace zamienia kropkę na przecinek
        balance_text = f'{self.balance:.2f}'.replace('.', ',')
        print(f'Bank Account No: {formatted}')
        print(f'Balance: PLN {balance_text}')
        print()


def main():
    # 1. Tworzymy konto
    account = BankAccount('12 3456 5555 9090 1111 0000 7722')
    # 2. Saldo
    account.show_info()
    # 3. Wpłata 25,30
    account.deposit(25.30)
    # 4. Saldo
    account.show_info()
    # 5. Wypłata 31,70 - za mało środków, pojawi się komunikat
    account.withdraw(31.70)
    # 6. Saldo (bez zmian)
    account.show_info()
    # 7. Wypłata 14
    account.withdraw(14)
    # 8. Saldo
    account.show_info()

if __name__ == "__main__":
    main()
