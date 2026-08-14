# Seatwork 1
from pyscript import display, document


fullname = 'Raven Denum'  # string
age1 = 15  # integer
height1 = 152 # integer
countries_1 = ['France','Australia','Japan'] # list
student_type = False # boolean
dictionary = {'color':'red',
            'car_brand':'BYD',
            'shoe_size': '5',
            'best_friend': 'Rodolfo Lance Maria Sabine'}
setvariable = set(['mango','apple','pear','orange','grapes'])
tuplevariable = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')

    


display(f'Hello! My name is {fullname}. I am {age1} years old.', target='result')
document.getElementById('result').innerHTML = f'Hello! My name is <i>{fullname}</i>. <br><br> I am {age1} years old. <br><br> I am {height1} cm tall. <br><br> I want to visit {countries_1}. <br><br> I am an old student. <br><br> My favorite fruits are {setvariable}. <br><br> The days of the week are {tuplevariable}.' 