people = [{"name":"asha" , "age": 22},
          {"name":"gayu" , "age": 16},
          {"name":"pavi" , "age": 28}]
name = list(map(lambda x : x["name"],filter(lambda x : x["age"] >=18, people)))
print(name)