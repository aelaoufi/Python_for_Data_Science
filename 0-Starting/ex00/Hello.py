ft_list  = ["Hello", "tata!"] #ordered mutable
ft_tuple = ("Hello", "toto!") #ordered immutable
ft_set   = {"Hello", "tutu!"} #unordered mutable
ft_dict  = {"Hello" : "titi!"} #ordered mutable

# modify list
ft_list[1] = "World"

# modify typle
ft_tuple = ("Hello", "Morocco!")

# modify set
ft_set.remove("tutu!")
ft_set.add("Benguerir!")

# modify dict
ft_dict["Hello"] = "1337Benguerir!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)