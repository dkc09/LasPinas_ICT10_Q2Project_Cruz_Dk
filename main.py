from pyscript import document

# Avengers membership list (civilian names).
club_members = {
    "tony stark", "steve rogers", "thor odinson", "bruce banner",
    "natasha romanoff", "clint barton", "peter parker", "wanda maximoff",
    "vision", "sam wilson", "james rhodes", "scott lang",
    "hope van dyne", "t'challa", "carol danvers", "nick fury"
}


def candidate_checker(e):
    # Get the first and last name entered on the homepage.
    f_name = document.getElementById("first_name").value.strip()
    l_name = document.getElementById("last_name").value.strip()
    result = document.getElementById("result")

    if not f_name or not l_name:
        result.innerHTML = "Please enter both your first name and last name."
        return

    candidate = f"{f_name} {l_name}"
    member_checker = candidate.casefold() in club_members

    if member_checker:
        result.innerHTML = (
            f"Welcome, {candidate}! You are an official member of the Avengers."
        )
    else:
        result.innerHTML = (
            f"Sorry, {candidate}. Your name is not on the Avengers member list."
        )


# Non-metal elements: symbol -> (element name, atomic number, atomic mass).
non_metals = {
    "H": ("Hydrogen", 1, "1.008"),
    "He": ("Helium", 2, "4.0026"),
    "C": ("Carbon", 6, "12.011"),
    "N": ("Nitrogen", 7, "14.007"),
    "O": ("Oxygen", 8, "15.999"),
    "F": ("Fluorine", 9, "18.998"),
    "Ne": ("Neon", 10, "20.180"),
    "P": ("Phosphorus", 15, "30.974"),
    "S": ("Sulfur", 16, "32.06"),
    "Cl": ("Chlorine", 17, "35.45"),
    "Ar": ("Argon", 18, "39.948"),
    "Se": ("Selenium", 34, "78.971"),
    "Br": ("Bromine", 35, "79.904"),
    "Kr": ("Krypton", 36, "83.798"),
    "I": ("Iodine", 53, "126.90"),
    "Xe": ("Xenon", 54, "131.29"),
    "Rn": ("Radon", 86, "222"),
}


def element_checker(e):
    # Look up the non-metal using the symbol entered by the user.
    element_symbol = document.getElementById("element_name").value.strip().title()
    result_box = document.getElementById("result")
    result = non_metals.get(element_symbol)

    if result is None:
        result_box.innerHTML = (
            "Element not found. Enter a valid non-metal symbol, such as H, O, Cl, or Ne."
        )
    else:
        result_box.innerHTML = f'''
        <b>Symbol:</b> {element_symbol}<br>
        <b>Element:</b> {result[0]}<br>
        <b>Atomic Number:</b> {result[1]}<br>
        <b>Atomic Mass:</b> {result[2]}
        '''


# Drill 2: Avengers roster with civilian names and superhero identities.
avengers_roster = [
    ("Tony Stark", "Iron Man"),
    ("Steve Rogers", "Captain America"),
    ("Thor Odinson", "Thor"),
    ("Bruce Banner", "Hulk"),
    ("Natasha Romanoff", "Black Widow"),
    ("Clint Barton", "Hawkeye"),
    ("Peter Parker", "Spider-Man"),
    ("Wanda Maximoff", "Scarlet Witch"),
    ("Vision", "Vision"),
    ("Sam Wilson", "Falcon / Captain America"),
    ("James Rhodes", "War Machine"),
    ("Scott Lang", "Ant-Man"),
    ("Hope van Dyne", "Wasp"),
    ("T'Challa", "Black Panther"),
    ("Carol Danvers", "Captain Marvel"),
    ("Nick Fury", "S.H.I.E.L.D. Director"),
]


def show_members():
    # Build a card for every name in the current roster.
    member_list = document.getElementById("member-list")
    cards = []
    for name, hero_name in avengers_roster:
        cards.append(
            f'<div class="col-sm-6 col-lg-4"><div class="member-card">'
            f'<strong>{name}</strong><span>{hero_name}</span></div></div>'
        )
    member_list.innerHTML = "".join(cards)


def result_checker(e):
    # Add a new member from the two form fields.
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()
    output = document.getElementById("output")

    if not first_name or not last_name:
        output.innerHTML = "Please enter both a first name and a last name."
        return

    full_name = f"{first_name} {last_name}"
    current_names = [name.casefold() for name, hero in avengers_roster]

    if full_name.casefold() in current_names:
        output.innerHTML = f"{full_name} is already on the roster."
        return

    avengers_roster.append((full_name, "New team member"))
    output.innerHTML = f"{full_name} has been added to the Avengers roster."
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""
    show_members()


# Display the starting roster when PyScript loads the page.
show_members()
