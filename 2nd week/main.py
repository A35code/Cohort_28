age = 21
age_int: int = 20

name = "Emmanuel"
name_str: str = "Emmanuel is awesome"

cgpa = 4.7
cgpa_float: float = 5.0

is_abroad = False
should_be_jailed: bool = True

empty: None = None

#this is a comment

#built in functions(print,input, type)

print(age)


age_type = type(age)
print(age_type)

#Variable naming rules
#1. start variable names with either letters or underscore.
#2. variable should only contain numbers,letters and underscore

#bad examples - 2age_type = type(age), my best friend = "ace"

#variable naming conventions
#1. Snake Case(python, rust) - variables and functions
age_1 = 2
hungry = True
is_rich = True
dob = 5/9/2000

#2. Camel case (other languages other than python and rust) - variales and funcions
age2 = 2
hungryForYou = True
isPoor = False

#3. Pascal case (all languages) - classes, enums, interfaces,traits
Age1 = 2
HungryForYou = True
IsRich = True

#4. Constant case/ Upper case (all languages) - constants 