import mysql.connector as m
db = m.connect(
    host="localhost",
    user="root",
    passwd="PFH#9kgrw",
    database="tour_n_travel"
)
cur = db.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS information (
    sr_no INT PRIMARY KEY,
    name VARCHAR(20),
    surname VARCHAR(20),
    phoneno VARCHAR(11),
    age INT,
    total_people INT,
    total_amt FLOAT
)
""")

def booking_of_customer():
    print("-------- WELCOME TO YELLOW WOOD TOURS AND TRAVELS ----------")

    sr_no = int(input("Enter serial number: "))
    name = input("Enter name: ")
    surname = input("Enter surname: ")
    phoneno = input("Enter phone number: ")
    age = int(input("Enter age: "))
    total_people = int(input("Enter total number of people joining: "))
    print("\nFood Arrangement")
    print("1. Regular Food (₹450)")
    print("2. Jain Food (₹550)")
    food_choice = int(input("Enter choice: "))

    food_people = int(input("Enter number of people taking food: "))
    fc = 0
    if food_choice == 1:
        fc = food_people * 450
    elif food_choice == 2:
        fc = food_people * 550

    print("\nChoose Destination:")
    print("1. Manali")
    print("2. Rishikesh")
    print("3. Goa")
    print("4. Kedarnath")
    print("5. Kerala")

    place = input("Enter place name: ").lower()

    pp = 0
    et = 0

    if place == "manali":
        print("1. Oct–Feb (₹13000)")
        print("2. Jul–Aug (₹10000)")
        pk = input("Choose package: ")
        pp = total_people * (13000 if pk == "1" else 10000)

    elif place == "rishikesh":
        print("1. Jan–Jun (₹17000)")
        print("2. Jul–Dec (₹18000)")
        pk = input("Choose package: ")
        pp = total_people * (17000 if pk == "1" else 18000)

    elif place == "goa":
        print("1. Oct–Feb (₹9000)")
        print("2. Jul–Aug (₹11000)")
        pk = input("Choose package: ")
        pp = total_people * (9000 if pk == "1" else 11000)

    elif place == "kedarnath":
        print("1. May–Sep (₹19000)")
        print("2. Oct–Apr (₹16999)")
        pk = input("Choose package: ")
        pp = total_people * (19000 if pk == "1" else 16999)

    elif place == "kerala":
        print("1. Jan–Jun (₹15399)")
        print("2. Jul–Dec (₹13000)")
        pk = input("Choose package: ")
        pp = total_people * (15399 if pk == "1" else 13000)
    # EXTRA ACTIVITIES
    extra = input("Do you want extra activities? (yes/no): ")
    if extra == "yes":
        et = int(input("Enter extra activity cost: "))

    # BILLING
    total = fc + pp + et
    cgst = total * 0.05
    sgst = total * 0.05
    total_amt = total + cgst + sgst

    print("\n******** BILL DETAILS ********")
    print("Food Charges:", fc)
    print("Tour Package:", pp)
    print("Extra Activities:", et)
    print("Total Payable Amount:", total_amt)

    cur.execute(
        "INSERT INTO information VALUES (%s,%s,%s,%s,%s,%s,%s)",
        (sr_no, name, surname, phoneno, age, total_people, total_amt)
    )
    db.commit()

    print("\nTHANK YOU FOR CHOOSING YELLOW WOOD TOURS AND TRAVELS")

def display_customer_data():
    cur.execute("SELECT * FROM information")
    print("\nALL CUSTOMER RECORDS")
    for row in cur:
        print(row)

def delete_customer_data():
    ph = input("Enter phone number to delete record: ")
    cur.execute("DELETE FROM information WHERE phoneno=%s", (ph,))
    db.commit()
    print("Record deleted successfully")

def update_customer_data():
    old = input("Enter old phone number: ")
    new = input("Enter new phone number: ")
    cur.execute("UPDATE information SET phoneno=%s WHERE phoneno=%s", (new, old))
    db.commit()
    print("Phone number updated successfully")

def main():
    while True:
        print("\n1. Add Booking")
        print("2. Update Mobile Number")
        print("3. Delete Customer")
        print("4. Display All Customers")
        print("5. Exit")

        ch = int(input("Enter choice: "))
        if ch == 1:
            booking_of_customer()
        elif ch == 2:
            update_customer_data()
        elif ch == 3:
            delete_customer_data()
        elif ch == 4:
            display_customer_data()
        elif ch == 5:
            break
        else:
            print("Invalid choice")

main()
