###
# Program główny (w kursie: smartphone.py)
# Używa klas z plików contact.py i contact_list.py
#
import contact       # moduł z klasą Contact
import contact_list  # moduł z klasą Contact_List

def main():
    # tworzymy obiekt: listę kontaktów w telefonie
    phone_contacts = contact_list.Contact_List()

    # dodajemy cztery kontakty: najpierw tworzymy obiekt Contact, potem dodajemy go do listy
    phone_contacts.add_contact(contact.Contact('John Brown', 'brown@onet.pl', '555234000'))
    phone_contacts.add_contact(contact.Contact('Anna May', 'am@o2.pl', '232000199'))
    phone_contacts.add_contact(contact.Contact('George Small', 'smallg@google.pl', '222999100'))
    phone_contacts.add_contact(contact.Contact('Paola Big', 'bigpaola@poczta.pl', '100200300'))

    # wyświetlamy listę kontaktów
    phone_contacts.display_contacts()

if __name__ == "__main__":
    main()
