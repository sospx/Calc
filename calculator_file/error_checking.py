def incorrect_symbols(expression):
    correct_symbols = "0123456789.+-*/|^%()"
    sp = ["1"] * len(expression)
    sp_incor = []
    is_correct = True
    for ind in range(len(expression)):
        if expression[ind] not in correct_symbols:
            sp[ind] = "0"
            sp_incor.append(expression[ind])
            is_correct = False
            break
    if not is_correct:
        str_sp = "".join(sp).replace("0", "↑", 1).replace("1", " ")
        return str_sp
    return False


