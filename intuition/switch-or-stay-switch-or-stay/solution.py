def chance_if_switch(doors, opened, host_knows):
    remaining_other = doors - 1 - opened
    if host_knows:
        return (doors - 1) / (doors * remaining_other)
    else:
        return 1 / (doors - opened)

