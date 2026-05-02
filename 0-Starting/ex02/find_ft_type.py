def all_thing_is_obj(object: any) -> int:
	obj_name = type(object).__name__.capitalize()
	obj_type = type(object)

	if (type(object) is str):
		print(f"{object} is in the kitchen : {obj_type}")
	elif (type(object) in (tuple, list, set, dict)):
		print(f"{obj_name} : {obj_type}")
	else:
		print("Type not found")
	return (42)
