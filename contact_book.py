import os
import json
CONTACTS_FILE = "contacts.json"
def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, 'r') as f:
            return json.load(f)
    return {}
def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=4)
def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")
    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    if name.lower() in [k.lower() for k in contacts]:
        print(f"Contact '{name}' already exists. Use Update option to modify.")
        return
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()
    address = input("Enter address: ").strip()
    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }
    save_contacts(contacts)
    print(f"\nContact '{name}' added successfully!")
def view_contacts(contacts):
    print("\n--- ALL CONTACTS ---")
    if not contacts:
        print("No contacts found.")
        return
    print(f"{'#':<4} {'Name':<20} {'Phone':<15}")
    print("-" * 42)
    for i, (name, info) in enumerate(sorted(contacts.items()), 1):
        print(f"{i:<4} {name:<20} {info['phone']:<15}")
def search_contact(contacts):
    print("\n--- SEARCH CONTACT ---")
    keyword = input("Enter name or phone to search: ").strip().lower()
    found = False
    for name, info in contacts.items():
        if keyword in name.lower() or keyword in info['phone']:
            print("\n" + "=" * 35)
            print(f"  Name    : {name}")
            print(f"  Phone   : {info['phone']}")
            print(f"  Email   : {info['email']}")
            print(f"  Address : {info['address']}")
            print("=" * 35)
            found = True
    if not found:
        print("No matching contact found.")
def update_contact(contacts):
    print("\n--- UPDATE CONTACT ---")
    name = input("Enter the name of the contact to update: ").strip()
    # Case-insensitive match
    matched_key = None
    for key in contacts:
        if key.lower() == name.lower():
            matched_key = key
            break
    if not matched_key:
        print(f"Contact '{name}' not found.")
        return
    print(f"\nUpdating contact: {matched_key}")
    print("(Press Enter to keep existing value)\n")
    old = contacts[matched_key]
    new_phone = input(f"Phone [{old['phone']}]: ").strip()
    new_email = input(f"Email [{old['email']}]: ").strip()
    new_address = input(f"Address [{old['address']}]: ").strip()
    contacts[matched_key]['phone'] = new_phone if new_phone else old['phone']
    contacts[matched_key]['email'] = new_email if new_email else old['email']
    contacts[matched_key]['address'] = new_address if new_address else old['address']
    save_contacts(contacts)
    print(f"\nContact '{matched_key}' updated successfully!")
def delete_contact(contacts):
    print("\n--- DELETE CONTACT ---")
    name = input("Enter the name of the contact to delete: ").strip()
    matched_key = None
    for key in contacts:
        if key.lower() == name.lower():
            matched_key = key
            break
    if not matched_key:
        print(f"Contact '{name}' not found.")
        return
    confirm = input(f"Are you sure you want to delete '{matched_key}'? (y/n): ").strip().lower()
    if confirm == 'y':
        del contacts[matched_key]
        save_contacts(contacts)
        print(f"Contact '{matched_key}' deleted successfully.")
    else:
        print("Delete cancelled.")
def main():
    contacts = load_contacts()
    print("=" * 40)
    print("         CONTACT BOOK APPLICATION")
    print("=" * 40)
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("\nEnter your choice (1-6): ").strip()
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            view_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            update_contact(contacts)
        elif choice == '5':
            delete_contact(contacts)
        elif choice == '6':
            print("\nThank you for using Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
if __name__ == "__main__":
    main()
