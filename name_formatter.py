full_name = input("Enter your full name (First, Middle, Last): ")

name_parts = [name.strip() for name in full_name.split(',')]

if len(name_parts) >= 3:
    first_name = name_parts[0]
    middle_name = name_parts[1]
    last_name = name_parts[2]

    capitalized_first_name = first_name.title()
    capitalized_last_name = last_name.title()

    if middle_name:
        middle_initial = middle_name[0].upper() + '.'
    else:
        middle_initial = ''

    formatted_name = f"{capitalized_last_name}, {capitalized_first_name} {middle_initial}".strip()

    print("Formatted Name:", formatted_name)
else:
    print("Your input is invalid. Please enter your name in this format: First, Middle, Last.")