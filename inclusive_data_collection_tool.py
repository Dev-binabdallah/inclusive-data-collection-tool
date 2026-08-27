# Introduction and privacy message.
print("INCLUSIVE DATA COLLECTION TOOL")
print()

print("Welcome. This tool is designed to collect information respectfully and confidentially to better understand the needs,")
print("challenges, and support required by persons with disabilities. Your participation is voluntary,")
print("and your information will only be collected with the appropriate consent.")
print("Your personal data will be kept private and protected, and it will only be accessed or used for the intended purpose.")

# Ask and validate age
while True:
    age = int(input("Please enter your age: "))
    if age < 0 or age > 110:
        print("Invalid age. Please enter an age between 0 and 110.")
    else:
        break

if age >= 18:
    while True:
        consent = input("Do you agree to participate and provide your information? (yes/no): ")
        if consent == "yes":
            caregiver_name = "not required"
            caregiver_relation = "not required"
            break

        elif consent == "no":
            print("You did not provide consent. No further information will be collected. Thanks.")
            quit()
        else:
            print("Invalid answer. please enter yes or no.")

# Caregiver consent for minors
else:
    print("The participant is below 18 years old. Consent from caregiver is required.")
    caregiver_name = input("Enter the caregiver's name: ")
    caregiver_relationship = input("Enter the caregiver relationship to the participant: ")
    while True:
        caregiver_consent = input("Does the caregiver give consent? (yes/no) ")
        if caregiver_consent == "yes":
            consent = "Caregiver consent given"
            break
        elif caregiver_consent == "no":
            print("Caregiver consent not provided. No further information will be collected. Thanks.")
            quit()
        else:
            print("Invalid anser. Please enter yes or no.")    

# Collect personal details
print("PERSONAL DETAILS")
print()

full_name = input("Enter your full name: ")
while full_name == "":
    print("Name cannot be empty. ")
    full_name = input("Enter full name: ")
gender = input("Enter gender: ")
while gender == "":
    print("Gender cannot be empty: ")
    gender = input("Enter gender: ")
location = input("Enter location: ")
while location == "":
    print("Location cannot be empty.")
    location = input("Enter location: ")
contact = input("Enter contact information: ")
while contact == "":
    print("Contact cannot be empty.")
    contact = input("Enter contact information: ")
print()

# List of disability types
print("TYPE OF DISABILITY")
print()

# A list that stores the available disability options.
disability_types = [
    "Physical impairement", "Visual impairement", "Hearing Impairment", 
    "Intellectual impairement", "Psychosocial impairment", "Multiple impairements",
    "other"
    ]

# A loop that displays each disability option.
for number in range(len(disability_types)):
    print(f"{number + 1}. {disability_types[number]}")

# Validate disability selection
while True:
    disability_choice = int(input("Select the number that matches the disability type: "))
    if disability_choice >= 1 and disability_choice <= len(disability_types):
        disability = disability_types[disability_choice - 1]
        break
    else:
        print("Invalid choice. Please select a number from the list.")

# Handle 'other' option
if disability == "other":
    other_disability = input("Please describe the disability: ")
    while other_disability == "":
        print("Description cannot be empty.")
    disability = other_disability
