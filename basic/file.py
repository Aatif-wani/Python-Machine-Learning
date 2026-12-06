with open("practice.txt", "w") as f:
    f.write("Hi everyone\nwe are learning File I/O \nusing java\ni like programming in java.")

with open("practice.txt", "r") as f:
    data = f.read()
    new = data.replace("java" , "python")
with open("practice.txt", "w") as f:
    f.write(new)
     