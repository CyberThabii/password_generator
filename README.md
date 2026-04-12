# Password Generator (Python)

## Description

This is an interactive password generator written in Python. It allows users to create secure passwords by selecting the desired length and choosing which types of characters to include.


## Features

* User-defined password length
* Option to include uppercase letters
* Option to include lowercase letters
* Option to include numbers
* Option to include symbols
* Input-based command line interaction
* Prevents generation if no character type is selected

---

## Technologies Used

* Python 3
* Built-in libraries:

  * `random`
  * `string`


## How It Works

1. The program prompts the user to enter a password length
2. The user chooses which character types to include
3. The program combines the selected character sets
4. A random password is generated and displayed


## How to Run

1. Ensure Python is installed on your system
2. Save the code in a file named:

```
password_generator.py
```

3. Run the program:

```
python password_generator.py
```


## Example Usage

```
Password length: 10
Do you want to include uppercase letters? (Yes/No): yes
Do you want to include lowercase letters? (Yes/No): yes
Do you want to include numbers? (Yes/No): no
Do you want to include symbols? (Yes/No): yes

Your generated password: A!kLm#Pq@z
```

## Important Note

If no character type is selected, the program will display the following message:

```
You need to pick at least one character type.
```


## Future Improvements

* Add input validation for incorrect values
* Ensure at least one character from each selected category is included
* Develop a graphical user interface
* Add a password strength checker

## Author

Thabile Mabaso
