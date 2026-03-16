password = "huEht65"

def analyze_password(
        password,
        min_length=8,
        require_digit=True,
        require_upper=True,
        require_symbol=True,
        banned_words=None,
):
    SPECIALNI_SYMBOLY = "!@#$%^&*()-_=+[]{};:,.?"
    missing_rules = []
    splnena_pravidla_count = 0
    if len(password) > min_length:
        splnena_pravidla_count +=1
    else:
        missing_rules.append("min_length")

    for char in password:
        if char .isdigit():
            splnena_pravidla_count +=1
        else:
            missing_rules.append("require_digit")
    for char in password:

    has_special_symbol = False
    for char in password:
        if char in SPECIALNI_SYMBOLY:
        has_special_symbol = True
        break

