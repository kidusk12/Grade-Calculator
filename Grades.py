def get_subjct_count ():
      while True:
          try:
           
            subject = int(input("how many subjects do you take? "))
            if subject < 1:
               print ("invalid subject number")
            else:
               return subject
               
          except ValueError:
                   print ("please enter a whole number")
          

def takes_grades(subject):
     grades = []
     for i in range (1, subject+1):     
          while True:
                try:
                  score = float(input (f"How much did you get on subject {i} ? "))
                  if score < 0 or score > 100:
                      print ("invalid subject number")
                  else:
                      grades.append (score)  
                      break  
                except ValueError:
                          print ("please enter a whole number")
     return grades        
        

def avg_grade (grades):
     avg =  sum(grades) / len(grades)
     return  avg
     
def highest_grade (grade_list):
     highest = max(grade_list)
     return highest
     
def lowest_grade (grade_list):
     lowest = min(grade_list)
     return lowest
     
def get_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
    
def display_grades(grades,count):
     average  = avg_grade(grades)
     lettergrade = get_letter_grade(average)
     high = highest_grade(grades)
     low = lowest_grade(grades)
     
     print(f"You've taken  {count} subjects")
     print(f"Your Grade is {average:.2f} ({lettergrade})")
     print(f"Your lowest is {low}")
     print(f"Your highest is {high}")

def main():

    while True:

        subject = get_subjct_count()
        grades = takes_grades(subject)
        display_grades(grades,subject)

        again = input("Do you want to calculate again? (y/n): ")

        if again.lower() != "y":
            print("Goodbye!")
            break


main()
