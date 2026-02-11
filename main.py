def get_positive_int(prompt):
    """Prompt user for a positive integer with validation."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
def collect_slam_book_data(num_people, questions):
    """Collect answers for each person."""
    slam_book = []
    for i in range(num_people):
        print(f"\n--- Person {i+1} ---")
        person_data = {}
        for q in questions:
            answer = input(f"{q}: ").strip()
            person_data[q] = answer if answer else "N/A"
        slam_book.append(person_data)
    return slam_book
def display_slam_book(slam_book, questions):
    """Display the slam book in a table format."""
    print("\n===== SLAM BOOK ENTRIES =====")
    header = " | ".join(questions)
    print(header)
    print("-" * len(header))
    for entry in slam_book:
        row = " | ".join(entry[q] for q in questions)
        print(row)
def main():
    print("Welcome to the Python Slam Book!")
    questions = [
        "Name",
        "Nickname",
        "Favourite Colour",
        "Favourite Food",
        "Hobby",
        "A Message for the Future"
    ]
    num_people = get_positive_int("Enter the number of people: ")
    slam_book = collect_slam_book_data(num_people, questions)
    display_slam_book(slam_book, questions)
if __name__ == "__main__":
    main()
How It Works
Questions are predefined but can be easily changed.
Input validation ensures the number of people is a positive integer.
Empty answers are replaced with "N/A".
Data is displayed in a clean table format.
Example Run
Welcome to the Python Slam Book!
Enter the number of people: 2
--- Person 1 ---
Name: Alice
Nickname: Ally
Favourite Colour: Blue
Favourite Food: Pizza
Hobby: Reading
A Message for the Future: Stay curious!
--- Person 2 ---
Name: Bob
Nickname: Bobby
Favourite Colour: Green
Favourite Food: Pasta
Hobby: Cycling
A Message for the Future: Keep moving forward!
===== SLAM BOOK ENTRIES =====
Name | Nickname | Favourite Colour | Favourite Food | Hobby | A Message for the Future
---------------------------------------------------------------------------------------
Alice | Ally | Blue | Pizza | Reading | Stay curious!
Bob | Bobby | Green | Pasta | Cycling | Keep moving forward!
If you want, I can also make a version that saves the slam book to a CSV file so it can be opened in Excel.
Do you want me to add that?