# Seatworkk 2 - Second Quarter
from pyscript import display, document


def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '
    
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    if registration != 'registered':
        display(f'Not eligible student is not registered, plesae consult with your PE teacher.', target='output')
    elif clearance != 'cleared':
        display(f'Not eligible, please obtain a medical clearance from the clinic.', target='output')
    elif section == 'emerald':
        display(f'Congratulations! You are now part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="green hornets.jpg" class="img-fluid" style="max-width:300px;">'
    elif section == 'ruby':
        display(f'Congratulations! You are now part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="yellow tigers.jpg" class="img-fluid" style="max-width:300px;">'
    elif section == 'sapphire':
        display(f'Congratulations! You are now part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="blue bears.jpg" class="img-fluid" style="max-width:300px;">'
    else: 
        display(f'Congratulations! You are now part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="red bulldogs.jpg" class="img-fluid" style="max-width:300px;">'