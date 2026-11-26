###
# Klasa Contact - jeden kontakt w telefonie
#
class Contact:
    def __init__(self, name, email, telephone):
        self.name = name
        self.email = email
        self.telephone = telephone

    # tekstowy opis kontaktu (używa go print)
    def __str__(self):
        # :<15 i :<22 ustawiają stałą szerokość kolumn, dzięki temu dane są równo pod sobą
        return f'{self.name:<15}{self.email:<22}{self.telephone}'
