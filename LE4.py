import os

def doc_path():
    return os.path.expanduser("~/Documents")

def reg_student(doc_path):
    print("\n=== Register Student ===")
    student_no = input("Student No.: ")
    last_name = input("Last Name: ")
    first_name = input("First Name: ")
    middle_initial = input("Middle Initial: ")
    program = input("Program: ")
    age = input("Age: ")
    gender = input("Gender: ")
    birthday = input("Birthday: ")
    contact_no = input("Contact Number: ")

    data = [
        f"Student No.: {student_no}",
        f"Full Name: {last_name}, {first_name} {middle_initial}.",
        f"Program: {program}",
        f"Age: {age}",
        f"Gender: {gender}",
        f"Birthday: {birthday}",
        f"Contact Number: {contact_no}"
    ]

    fpath = os.path.join(doc_path, f"{student_no}.txt")

    try:
        with open(fpath, "w") as f:
            for line in data:
                f.write(line + "\n")
        print(f"Student record saved successfully at {fpath}")
    except Exception as e:
        print(f"Error saving record: {e}")

def student_record(doc_path):
    print("\n=== Open Student Record ===")
    student_no = input("Enter Student No.: ")
    file_path = os.path.join(doc_path, f"{student_no}.txt")

    try:
        with open(file_path, "r") as f:
            print("\nStudent Record:")
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print("Student record not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    documents_path = doc_path()
    print("Student Records Management System")
    print(f"Records will be saved in: {documents_path}")

    while True:
        print("\nMain Menu:")
        print("1. Register Student")
        print("2. Open Student Record")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            reg_student(documents_path)
        elif choice == "2":
            student_record(documents_path)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
