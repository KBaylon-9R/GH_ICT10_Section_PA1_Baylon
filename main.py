# conditional statements in python
from pyscript import display, document

def fever_check(e):
    document.getElementById('output').innerHTML = ''
    num1 = float(document.getElementById('input1').value)

    # convert Fahrenheit to Celsius
    celsius = (num1 - 32) * 5 / 9

    if celsius >= 37.8:
        display(f'{celsius} °C indicates a fever', target='output')
    else:
        display(f'{celsius} °C does not indicate a fever', target='output')
