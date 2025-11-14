print('Welcome to the student data organizer!')
sdata=[]

while True:
    print('select option ')

    print('1. Add student')
    print('2. Display all students')
    print('3. Update student information')
    print('4. Delete student')
    print('5. Display subjects offered')
    print('6. Exit')

    option=int(input('Enter your choice'))
    match option:
        case 1: 
            print('enter student details')

            id = int(input("Enter Student ID: "))
            name = input("Enter Student Name: ")
            age = int(input("Enter Student Age: "))
            grade = input("Enter Student Grade: ")
            dob = input("Enter Student Birth Date (DD/MM/YYYY) : ")
            subject = input("Enter Student Subject: ")
            sdata.append({"id": id, "name": name, "age": age, "grade": grade, "dob": dob, "subject": subject})

            print('data added')

                      
        case 2:
            if not sdata:
                print("No students to display.")
            else:
                for s in sdata:
                    print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']} | DOB: {s['dob']} | Subjects: {s['subject']}")
            print(" ")
        

        case 3:
            update=input('enter the id ')
            student = None
            for s in sdata:
                if str(s['id']) == update:
                    student = s
                    break

            if student is None:
                print(f"No student found with ID {update}.")
            else:
                n_name = input(f"Enter new name:")
                if n_name:
                    student['name'] = n_name

                n_age = input(f"Enter new age:")
                if n_age:
                    student['age'] = int(n_age)

                n_grade = input(f"Enter new grade:")
                if n_grade:
                    student['grade'] = n_grade

                n_subjects = input("Enter new subjects (comma-separated):")
                if n_subjects:
                    student['subject'] = [x.strip() for x in n_subjects.split(",") if x]

                print(f"Student ID {update} updated.")
            
          
            
        case 4:
            h=input('enter student id ')
            for i in sdata:
                if str(i["id"]) == h:
                    sdata.remove(i)
                    print(f"Student with ID {h} deleted.")
                    break
    
    


        case 5:
            subjects = set()
            for s in sdata:
                subjects.add(s['subject'])
            print("Subjects offered:")
            for subject in subjects:
                print(subject)
        case 6:
            print ("Exiting the program.")
            break