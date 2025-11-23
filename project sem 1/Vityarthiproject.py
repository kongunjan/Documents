# Travel Package Price Calculator

import math

GST_RATE = 12.0  # percent

# Tiered prices per place
PRICE_TIERS = {
    (1, 3): 700,   # 1-3 places - ₹700 each
    (4, 7): 600,   # 4-7 places - ₹600 each
    (8, 10): 550   # 8-10 places - ₹550 each
}



# Language extra charges
LANGUAGE_PRICES = {
    "english": 1200,
    "hindi": 800,
    "spanish": 1350,
    "french": 1500
}

# Experience extra charges
EXPERIENCE_PRICES = {
    "beginner": 800,
    "intermediate": 1000,
    "expert": 1200
}



def get_price_per_place(num_places):
    """Return per-place price based on PRICE_TIERS."""
    for (low, high), price in PRICE_TIERS.items():
        if low <= num_places <= high:
            return price
    raise ValueError("Number of places out of supported range.")





def choose_from(prompt, options):
    """
    Simple helper to ask the user to choose. `options` is a list of strings.
    Returns the chosen option in lowercase.
    """
    options_display = "/".join(options)
    while True:
        choice = input(f"{prompt} ({options_display}): ").strip().lower()
        if choice in options:
            return choice
        print(f"Please enter one of: {options_display}")




def input_number_of_places():
    """Ask user for number of places (1-10)."""
    while True:
        raw = input("Enter number of places to visit (1-10): ").strip()
        if not raw.isdigit():
            print("Please enter a whole number.")
            continue
        n = int(raw)
        if 1 <= n <= 10:
            return n
        print("Number must be between 1 and 10.")


def main():
    print("=== Travel Package Price Calculator ===\n")

    num_places = input_number_of_places()
    per_place_price = get_price_per_place(num_places)
    base_cost = per_place_price * num_places

    print(f"\nSelected places: {num_places} -> ₹{per_place_price} per place, base = ₹{base_cost}")

    #prefered Language of the tourist guide you are applying for
    lang = choose_from("Choose language for your tourist guide", list(LANGUAGE_PRICES.keys()))
    lang_extra = LANGUAGE_PRICES[lang]
    print(f"Language: {lang.title()} -> extra ₹{lang_extra}")
  


    # Experience of the guide you are chooisng your yourself 
    exp = choose_from("Choose your guide experience, does he need to be"
     ,
                      list(EXPERIENCE_PRICES.keys()))
    exp_extra = EXPERIENCE_PRICES[exp]
    print(f"Guide experience: {exp.title()} -> extra ₹{exp_extra}")


    # Subtotal and tax
    subtotal = base_cost + lang_extra + exp_extra
    gst_amount = math.ceil((subtotal * GST_RATE) / 100)
    total = round(subtotal + gst_amount, 2)



    # Final breakdown
    print("\n--- Price breakdown ---")
    print(f"Base cost (places): ₹{base_cost}")
    print(f"Language extra:       ₹{lang_extra}")
    print(f"Experience extra:     ₹{exp_extra}")
    print(f"Subtotal:             ₹{subtotal}")
    print(f"GST @ {GST_RATE}%:        ₹{gst_amount}")
    print(f"Total payable:        ₹{total}")
    print("--- END OF BILL ---")
    print("\nThank you! \nSave this quote and contact the travel agent to confirm booking.")
main()

