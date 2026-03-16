def greet_patient(name):
    """Pozdraví pacienta jménem.

    Args:
        name (str): Jméno pacienta.

    Returns:
        None: Funkce nic nevrací.
    """
    print(f"Dobrý den, pane/paní {name}!")

# Volání
greet_patient("Novák")    # Dobrý den, pane/paní Novák!
greet_patient("Svobodová") # Dobrý den, pane/paní Svobodová!