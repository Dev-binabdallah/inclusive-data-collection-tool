# INCLUSIVE DATA COLLECTION TOOL

## Project Overview

The **Inclusive Data Collection Tool** is a Python command-line application designed to collect information from persons with disabilities in a respectful, structured, and privacy-conscious manner.

The program emphasizes the importance of **voluntary participation, informed consent, privacy, and confidentiality** before collecting personal information. It also includes separate consent procedures for adults and participants below the age of 18.

The collected information can help organizations better understand the challenges and support needs of persons with disabilities.

## Features

The application includes the following features:

* Displays an introduction and privacy notice.
* Collects and validates the participant's age.
* Requests consent before collecting personal information.
* Handles caregiver consent for participants under 18 years old.
* Collects personal details, including:

  * Full name
  * Age
  * Gender
  * Location
  * Contact information
* Provides a list of disability types for selection.
* Allows participants to describe a disability not included in the provided list.
* Collects information about concerns and challenges.
* Collects the participant's support needs.
* Displays a review of all collected information.
* Requests confirmation that the information is correct.
* Includes input validation to prevent empty or invalid responses.
* Stops the program if the required consent is not provided.

## Disability Categories

The program currently provides the following disability options:

1. Physical impairment
2. Visual impairment
3. Hearing impairment
4. Intellectual impairment
5. Psychosocial impairment
6. Multiple impairments
7. Other

If the participant selects **Other**, the program allows them to describe the disability in their own words.

## Consent Process

The program uses two different consent procedures depending on the participant's age.

### Participants Aged 18 and Above

Participants aged 18 or above are asked whether they agree to participate and provide their information.

* If the participant answers `yes`, the program continues.
* If the participant answers `no`, the program stops and no further information is collected.

### Participants Below 18

If the participant is below 18 years old, caregiver consent is required.

The program collects:

* Caregiver's name
* Caregiver's relationship to the participant
* Caregiver's consent

If caregiver consent is not provided, the program stops without collecting additional participant information.

## Input Validation

The program uses loops and conditional statements to validate user input.

Examples include:

* Age must be between `0` and `110`.
* Required personal information cannot be empty.
* Disability selection must match one of the available options.
* Consent and confirmation responses must be either `yes` or `no`.

This helps improve the accuracy and completeness of the collected information.

## Program Workflow

The application follows this general process:

Start
  |
  v
Display Introduction and Privacy Message
  |
  v
Collect and Validate Age
  |
  +----------------------+
  |                      |
Age >= 18              Age < 18
  |                      |
  v                      v
Participant Consent    Caregiver Consent
  |                      |
  +----------+-----------+
             |
             v
      Collect Personal Details
             |
             v
      Select Disability Type
             |
             v
      Collect Challenges
             |
             v
      Collect Support Needs
             |
             v
      Review Information
             |
             v
      Confirm Information
             |
             v
            End

## Technologies Used

This project was developed using:

* **Python 3**
* Python built-in functions and features, including:

  * `print()`
  * `input()`
  * Variables
  * Lists
  * `if`, `elif`, and `else` statements
  * `while` loops
  * `for` loops
  * String formatting using f-strings

No external libraries are required.

## How to Run the Program

### 1. Clone the repository

bash
git clone <your-repository-url>

### 2. Navigate to the project folder

bash
cd <your-project-folder>

### 3. Run the Python program

bash
python inclusive_data_collection.py

If your system uses `python3`, run:

bash
python3 inclusive_data_collection.py

## Example Interaction

INCLUSIVE DATA COLLECTION TOOL

Please enter your age: 25

Do you agree to participate and provide your information? (yes/no): yes

PERSONAL DETAILS

Enter your full name: John Doe
Enter gender: Male
Enter location: Nairobi
Enter contact information: 0712345678

TYPE OF DISABILITY

1. Physical impairment
2. Visual impairment
3. Hearing impairment
4. Intellectual impairment
5. Psychosocial impairment
6. Multiple impairments
7. Other

Select the number that matches the disability type: 1

CONCERNS AND CHALLENGES

Please describe the concerns or challenges you are facing: Difficulty accessing public buildings.

SUPPORT NEEDS

What type of support do you need? Accessibility support.

REVIEW OF COLLECTED INFORMATION

Full Name: John Doe
Age: 25
Gender: Male
Location: Nairobi
Contact: 0712345678

## Project Structure

text
inclusive-data-collection-tool/
│
├── inclusive_data_collection.py
└── README.md

## Privacy and Ethical Considerations

This project is designed as an educational data collection application and demonstrates basic principles of ethical data collection.

The program emphasizes:

* Voluntary participation
* Informed consent
* Caregiver consent for minors
* Respect for participants
* Privacy and confidentiality
* Collecting information only for the intended purpose

For real-world deployment, additional security measures should be implemented, such as secure data storage, encryption, access controls, data retention policies, and compliance with applicable data protection laws.

## Future Improvements

Possible improvements for future versions include:

* Using functions to organize the program into reusable sections.
* Adding error handling for non-numeric age and disability inputs.
* Allowing users to edit incorrect information instead of restarting the program.
* Saving collected data to a file or database.
* Adding unique participant identification numbers.
* Implementing stronger validation for phone numbers and other contact information.
* Adding date and time records for each submission.
* Creating a graphical user interface.
* Adding secure storage and access controls.
* Supporting multiple languages.

## Learning Objectives

This project demonstrates practical use of fundamental Python programming concepts, including:

* User input and output
* Variables and data types
* Lists
* Conditional statements
* `while` loops
* `for` loops
* Input validation
* Program flow control
* Data collection and review

## Author

**Abdullahi Abdi Mohamed**

## License

This project is currently intended for educational and learning purposes.


**Inclusive Data Collection Tool** -Promoting respectful, ethical, and inclusive data collection.
