# Phonebook Name Management System using Sorting

class Phonebook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, name, number):
        self.contacts.append({"name": name, "number": number})
        print(f"✅ {name} added successfully!")

    def display_contacts(self):
        if not self.contacts:
            print("📭 Phonebook is empty!")
            return
        print("\n📖 Phonebook Contacts:")
        for contact in self.contacts:
            print(f"Name: {contact['name']}, Number: {contact['number']}")

    def search_contact(self, name):
        found = False
        for contact in self.contacts:
            if contact["name"].lower() == name.lower():
                print(f"🔍 Found -> Name: {contact['name']}, Number: {contact['number']}")
                found = True
        if not found:
            print("❌ Contact not found!")

    def sort_contacts(self):
        # Sort by name using bubble sort (can replace with any sorting algorithm)
        n = len(self.contacts)
        for i in range(n):
            for j in range(0, n - i - 1):
                if self.contacts[j]["name"].lower() > self.contacts[j + 1]["name"].lower():
                    self.contacts[j], self.contacts[j + 1] = self.contacts[j + 1], self.contacts[j]
        print("✅ Contacts sorted alphabetically!")

# Main Menu
def main():
    phonebook = Phonebook()
    while True:
        print("\n====== Phonebook Menu ======")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Search Contact")
        print("4. Sort Contacts")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter Name: ")
            number = input("Enter Number: ")
            phonebook.add_contact(name, number)

        elif choice == "2":
            phonebook.display_contacts()

        elif choice == "3":
            name = input("Enter name to search: ")
            phonebook.search_contact(name)

        elif choice == "4":
            phonebook.sort_contacts()

        elif choice == "5":
            print("👋 Exiting Phonebook. Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
