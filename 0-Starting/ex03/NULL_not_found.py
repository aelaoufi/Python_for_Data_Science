

def null_not_found(object: any) -> int:
	obj_type = str(type(object))

	if (object is None):
		print(f"Nothing: {object} {obj_type}")
	elif (type(object) is float):
		print(f"Cheese: {object} {obj_type}")
	elif (type(object) is int):
		print(f"Zero: {object} {obj_type}")
	elif (not object):
		print(f"Empty: {object} {obj_type}")
	elif (type(object) is bool):
		print(f"Fake: {object} {obj_type}")
	else:
		print("Type not found")
		return (1)
	return (0)

