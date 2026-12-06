def typos(a: str, b: str) -> int:
    # Base cases: if one string is empty, return the length of the other
    if not a:
        return len(b)
    if not b:
        return len(a)

    # First characters match: move on to the rest of both strings
    if a[0] == b[0]:
        return typos(a[1:], b[1:])

    # First characters differ: try insert, delete, and replace (+1 edit)
    insert_op = typos(a, b[1:])
    delete_op = typos(a[1:], b)
    replace_op = typos(a[1:], b[1:])

    return 1 + min(insert_op, delete_op, replace_op)

