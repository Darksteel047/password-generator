# Password Generator 🛡️

## Overview

A beginner Python program that generates random passwords based on selected character types.
Demonstrates **functions, loops, dictionaries, and the random module**.

---

## Features

**Version 1 – Basic Generator**

* User specifies password length.
* Select character types using codes:

  * `A` = Uppercase letters
  * `a` = Lowercase letters
  * `1` = Numbers
  * `@` = Symbols
* Generates a password using random selection from the allowed characters.
* Handles invalid length or empty character sets.

---

## How to Use

1. Open `password_generator.py`.
2. Run the program.
3. Input password length and character codes when prompted:

   ```
   Enter the password length: 10
   Enter the password elements A for uppercase a for lowercase 1 for numbers @ for symbols, eg. Aa,A@1,Aa@1: Aa1@
   ```
4. The program outputs the generated password:

   ```
   Your password is: uQgByrQAsr
   ```

---

## Character Code Legend

| Code | Characters Included  |
| ---- | -------------------- |
| A    | Uppercase letters    |
| a    | Lowercase letters    |
| 1    | Digits 0–9           |
| @    | Symbols (!@#$%^&*()) |

---

## Examples

```
gen_password(8, "Aa1") → 'ojxQCLqb'
gen_password(10, "Aa@") → 'MNT%&sg@SU'



