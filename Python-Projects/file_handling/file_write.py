note = input("Enter the note:")

file = open("notes.txt", "w")

file.write(note)

file.close()

print("Note saved successfully")



