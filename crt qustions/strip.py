# rstrip()======>to remove the spaces at right hand side
# lstrip()======>to remove the spaces at left hand side
# strip()======>to remove the spaces at both sides

programing = input("enter the program name:")
p_name = programing.strip()
if p_name == "python":
    print("p_name")
elif p_name == "java":
    print("p_name")
elif p_name == "cpp":
    print("p_name")
else:
    print("wrong program name")