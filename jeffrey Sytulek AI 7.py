# Population data (code : value in millions)
popData = {
    'CA': 39.5,
    'TX': 30.0,
    'FL': 22.2,
    'NY': 19.8,
    'PA': 13.0,
    'IL': 12.8,
    'OH': 11.8,
    'GA': 10.9,
    'NC': 10.7,
    'MI': 10.1
}

# Function to get population by region code
def retrieve_pop(region_code, data_dict):
    # Check if the code exists in the dictionary
    if region_code in data_dict:
        # Return the matching population value
        return data_dict[region_code]
    else:
        # Return None if the code is not found
        return None


# Main function
def main():
    # Store all valid codes from the dictionary into a list
    valid_codes = []
    for code in popData:
        valid_codes.append(code)

    #simple string of valid codes for error messages
    codes_str = ""
    for i in range(len(valid_codes)):
        if i == len(valid_codes) - 1:
            codes_str += valid_codes[i]
        else:
            codes_str += f"{valid_codes[i]}, "

    # Keep asking until user enters a valid code or chooses to quit
    keep_running = True
    while keep_running:
        # Ask user for a code
        user_input = input("Please enter a country/state code: ")

        # Remove extra spaces and convert to uppercase
        user_code = user_input.strip().upper()

        # Call the function to get population
        result = retrieve_pop(user_code, popData)

        # If code is valid, show population and end loop
        if result is not None:
            print(f"{user_code} population = {result}")
            keep_running = False

        # If code is not valid, show error and ask to try again
        else:
            print(f"Error: '{user_code}' not recognized. Valid codes: {codes_str}")

            # Ask user if they want to try again
            retry_input = input("Would you like to try again? (yes/no): ")
            retry_answer = retry_input.strip().lower()

            if retry_answer == "yes" or retry_answer == "y":
                keep_running = True

            elif retry_answer == "no" or retry_answer == "n":
                print("Program terminated.")
                keep_running = False

            else:
                print("Program terminated.")
                keep_running = False


main()