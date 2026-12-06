def write_notes():
    note=input("enter a note:")
    with open("notes.txt","w") as f:
        f.write(note)
    print("note saved")

def read_notes():
    try:
     filename = input("enter the name of file:")
     with open(filename,"r") as file:
        data= file.read()
        print("your note is",data)
    except FileNotFoundError:
       print("enter a valid filename")
    finally:
       print("program has ended")

def repeat_note():
   note=input("type a note:")
   try:
       times=int(input("enter the number of repeatations of note:"))
       with open("repeated_notes.txt","w")as f:
         for _ in range(times):
          f.write(note+"\n")
       print("saved to repeated_notes.txt")
   except ValueError:
      print("enter a valid number")
     
      
      

write_notes()
read_notes()
repeat_note()
