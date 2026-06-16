# Q5. Create a File Reader System: (5 Marks) 
# • Ask user to enter a filename 
# • Try to open and read the file
#  • If file not found → print 'File does not exist!' 
#  • If file is empty → print 'File is empty!' 
#  • If success → print total number of lines in file
#   • Add finally block → print 'Operation complete!'



File_Reader = open(input("Enter a filename: "), "r")
try:
    if File_Reader.read() == " ":
        print("File is empty!")
    else:
        print("Total number of lines in file:",
              
     len(File_Reader.readlines()))
        
except FileNotFoundError:
    print("File does not exist!")
finally:
    print("Operation complete!")
    File_Reader.close()

  