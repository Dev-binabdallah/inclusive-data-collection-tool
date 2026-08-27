print("INCLUSIVE DATA COLLECTION TOOL")
print("Welcome. This tool is designed to collect information respectfully and confidentially to better understand the needs,")
print("challenges, and support required by persons with disabilities. Your participation is voluntary,")
print("and your information will only be collected with the appropriate consent.")
print("Your personal data will be kept private and protected, and it will only be accessed or used for the intended purpose.")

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


    
    
        
