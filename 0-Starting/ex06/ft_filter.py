def ft_filter(func, iterable):
    """replicate python's filter function"""
    if func is None:
        return [item for item in iterable if item]
    return [item for item in iterable if func(item)]
