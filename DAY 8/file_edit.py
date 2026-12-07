def write():
  str = input("Enter the paragraph: ")
  f = open("my_file.txt", "w")
  f.write(str)
  f.close()

def read():
  with open("my_file.txt", "r") as file:
    data = file.read()
  print("Original content:")
  print(data.title())
  print("Reversed content:")
  print(data[::-1])

write()
read()