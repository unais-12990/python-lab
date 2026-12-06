# Q12. Print the extension of a file name.

fname = input("Enter file name: ")

if "." in fname:
    print("Extension:", fname.rsplit(".", 1)[-1])
else:
    print("No extension found")
