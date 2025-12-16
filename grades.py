from pyscript import document

def general_weighted_average(e): #event to get gwa of the student and retrieve data
    english = float(document.getElementById('english').value) 
    filipino = float(document.getElementById('filipino').value)
    mathematics = float(document.getElementById('mathematics').value)
    science = float(document.getElementById('science').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)
    first_name = document.getElementById('firstname').value
    last_name = document.getElementById('lastname').value
    
    # Calculate the average of all 6 subjects (GWA)
    weighted_sum = (science * 5 + mathematics * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    
    # Display all results in the output div in the main file
    output = document.getElementById('output')
    output.innerHTML = f"""
    <b>Name:</b> {first_name} {last_name}<br><br>
    <b>Grade Summary:</b><br>
    English: {english:.0f}<br>
    Filipino: {filipino:.0f}<br>
    Mathematics: {mathematics:.0f}<br>
    Science: {science:.0f}<br>
    ICT: {ict:.0f}<br>
    P.E.: {pe:.0f}<br><br>
    <b>Your General Weighted Average is:</b> {gwa:.2f}
    """

def clear_fields(e): # To clear the content entered in the fields
    document.getElementById('firstname').value = ''
    document.getElementById('lastname').value = ''
    document.getElementById('english').value = ''
    document.getElementById('filipino').value = ''
    document.getElementById('mathematics').value = ''
    document.getElementById('science').value = ''
    document.getElementById('ict').value = ''
    document.getElementById('pe').value = ''
    document.getElementById('output').innerHTML = ''