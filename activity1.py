my_dict={"name":"sam",
         "age":"13",
         "gender":"male"
         }

my_dict["age"]=14
print(my_dict.pop("gender"))

print(my_dict)
print(my_dict["age"])

del my_dict
print(my_dict)
