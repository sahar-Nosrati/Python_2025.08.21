import random
import string
import re
import os 

created_password = {}

def create_password (length = 12) :
  punctuations = r"!$*-_@~"
  characters = string.ascii_letters + string.digits + punctuations

  password = "".join(random.choice(characters) for letter in range(length))
  created_password["password"] =  password

  return passwor_validation(created_password["password"])


def passwor_validation(password) :
  strigified_password = str(password)

  reg_exp = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*\W).{12}$"
  is_valid_password = bool(re.fullmatch(reg_exp, strigified_password))
  
  if (is_valid_password):
    pass_input = input("Please enter a key to continue process: ")

  try:
    while pass_input != None and pass_input != "":

        if pass_input == "q" or pass_input == "Q" :
            raise Exception(print(f" The {pass_input} verification will stop"))
            break

        if (pass_input == ""): 
            print("The inpute is wrong")
            break

        else :  print("Perfect, you want to continue process😀😀")
        break
        
  except:
        print("There is something wrong")
  else: 
        print("Verification of password and letter was successful")
  finally:
      print("The process was finished🔚🔚")
  
  return password


print(create_password())

#######################
#IOError, OSError
# print("\n--- IOError, OSError: when an I/O operation fails ---")
# try:
#     with open("/restricted/file.txt", "w") as f:
#         f.write("test")
# except IOError:
#     print("❌ I/O operation failed (maybe no permission)")
# else:
#     print("✅ File written successfully")
# finally:
#     print("✔ I/O handling complete")


# new_directory_path = "./test"
# new_doc_file_path = "./test/test.txt"




