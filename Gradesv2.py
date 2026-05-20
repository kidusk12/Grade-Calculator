import json
import os
grades_file = "grades.json"

def load_grades():
    if os.path.exists(grades_file):
         with open(grades_file, "r") as f:
            return json.load(f)
    return {}     

def get_subjct_count ():
      while True:
          try:
           
            subject = int(input("how many subjects do you take? "))
            subject_count = {"Subject count": subject}
            json.dump(subject_count,f)
            if subject < 1:
               print ("invalid subject number")
            else:
               with open("grade.json", "w")as f :
                    json.dump(subject, f)
               subject_json = json.dump(subject)
               return subject_json
               
          except ValueError:
                   print ("please enter a whole number")
   