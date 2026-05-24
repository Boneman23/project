with open("file_input.txt","r") as f:
    data = f.read()

data = data.split("\n")
nums = [int(x) for x in data if x.isdigit()]
with open("file_output.txt","w") as f:
    for num in nums:
        f.write(str(num*num) + "\n")