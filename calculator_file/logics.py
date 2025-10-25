def return_type(element):
    if element.replace(".", "", 1).isdigit() or element == ".":
        return "number"
    if element in "+-*/^|%~$":
        return "operator"
    elif element in "~$":
        return "unary_operator"
    elif element in "()":
        return "bracket"


def is_unary(operator):
    if operator in ["~", "$"]:
        return True
    return False


def return_equality(prev_el, curr_el):
    list_elements = [prev_el, curr_el]
    types_elements = [None, None]
    for ind in range(2):
        types_elements[ind] = return_type(list_elements[ind])
    if types_elements[0] == types_elements[1]:
        return True
    return False
