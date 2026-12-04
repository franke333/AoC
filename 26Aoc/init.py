import os
import datetime

day = datetime.datetime.today().day
input_path = f'{day:02d}.txt'
if input_path not in os.listdir('in/'):
    with open("in/"+input_path,'w') as fp:
        pass
else:
    print("input already exists")

solver_path = f'day{day}.py'
if solver_path not in os.listdir('solver/'):
    with open("solver/"+solver_path,'w') as fp:
        pass
else:
    print("solver already exists")

print("all set")