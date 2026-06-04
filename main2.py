file_read = open('Codingal.txt','r')
print("File in Read Mode -")
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt','w')
file_write.write("File in Write Mode...")
file_write.write("Hi I am a Penguin")
file_write.close()

file_append = open('Codingal.txt','w')
file_append.write("File in Append Mode...")
file_append.write("Hi I am a Penguin")
file_append.close()
