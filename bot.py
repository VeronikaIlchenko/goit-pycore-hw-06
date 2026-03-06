from classes import AddressBook, Record

def main():
    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    book.add_record(john_record)

    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    print("--- All records ---")
    for name, record in book.data.items():
        print(record)

    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(f"\n--- After editing John ---")
        print(john)

    found_phone = john.find_phone("5555555555")
    print(f"\nFound phone for {john.name.value}: {found_phone}")

    book.delete("Jane")
    print(f"\n--- After deleting Jane (Total: {len(book.data)}) ---")

if __name__ == "__main__":
    main()