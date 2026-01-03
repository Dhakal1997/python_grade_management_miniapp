#initialising dictionary
student_grades = {}

# Add a new student
def add_student(name, grade):
    student_grades[name] = grade
    print(f"Added {name} with a {grade} grade")
    
# Update a student
def update_student(name,grade) :
    if name in student_grades:
        student_grades[name] = grade
        print(f" {name} with marks are updated {grade}")
    
    else:
        print(f"{name} is not found")  
     
# Delete a student
def delete_student(name) :
    if name in student_grades:
        del student_grades[name]
        print(f"{name} has been delete successfully")
        
    else:
        print(f"{name} has not been found")  
        
# View all student 
def view_all_stdent():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"{name } : {grade}")
    
    else:
        print("No student found") 
        
def main():
    while True:
        print('\n Student Grade Management System')  
        print("1. Add Student")  
        print("2. Update Student") 
        print("3. Delete Student") 
        print("4. View Student")
        print("5. Exit")  
        
        choice =  int(input("Enter your choice = "))  
        if choice == 1:
            name = input("Enter student name = ")  
            grade = int(input("Enter student grade = ")) 
            add_student(name, grade)  
            
        elif choice == 2:
            name = input("Enter student name = ") 
            grade = int(input("Enter student grade = ")) 
            update_student(name, grade) 
            
        elif choice == 3:
            name = input("Enter student name = ")
            delete_student(name)
            
        elif choice == 4:
            view_all_stdent()
             
            
        elif choice == 5:
            print("closing the program")
            break
        
        else:
            print("Invalid input")
            
            
if __name__ == "__main__":
    
    main()
    
    
    
                  
                   
         
        
             
       
