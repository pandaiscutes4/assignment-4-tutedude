file1 = open('bye.txt', 'a')
writing_file = file1.write('Hello ')
print(writing_file)
file1.close() 
    


file1 = open('bye.txt', 'r')
reading_file = file1.read()
print(reading_file)
file1.close() 