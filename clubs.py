from pyscript import document

club_info = { #dictionary containing club details
    "Science Club": {
        "name": "Science Club",
        "description": "A club for students interested in exploring various scientific fields through experiments and projects.",
        "moderator": "Ms. Jameelyn Maramag",
        "meeting_dates": "Tuesdays (3:00pm - 4:00pm), Fridays (2:00pm - 3:00pm)",
        "location": "Room 404",
        "members": 18
    },
    "Math Club": {
        "name": "Math Club",
        "description": "A club that fosters a love for mathematics through problem-solving sessions and math competitions.",
        "moderator": "Mr. Gabuya",
        "meeting_dates": "Monday (2:30 PM - 4:30 PM)",
        "location": "Room 404",
        "members": 16
    },
    "Social Sciences Club": {
        "name": "Social Sciences Club",
        "description": "A club dedicated to exploring social sciences topics such as history, geography, and culture through discussions and activities.",
        "moderator": "Mr. Roberto Lim",
        "meeting_dates": "Tuesdays & Thursdays (3:00pm - 4:00pm)",
        "location": "Room 409",
        "members": 21
    },
    "Communication Arts Club": {
        "name": "Communication Arts Club",
        "description": "A club that enhances students' communication skills through public speaking, debates, and creative writing.",
        "moderator": "Ms. Yannis Fernandez",
        "meeting_dates": "Wednesday and Friday (3:00 - 4:00)",
        "location": "Room 406",
        "members": 23
    },
    "Cadet Officer Candidate Course (COCC)": {
        "name": "Cadet Officer Candidate Course (COCC)",
        "description": "A leadership training program that prepares students for roles in the cadet corps through drills, physical training, and leadership exercises.",
        "moderator": "SSgt Jemima David, PA (Res)",
        "meeting_dates": "Mondays, Wednesdays, Fridays (2:30pm - 4:30pm)",
        "location": "Quadrangle/Theatro Preciosa/4th Floor",
        "members": 24
    },
    "Glee Club": {
        "name": "Glee Club",
        "description": "A musical club that brings together students who love to sing and perform, focusing on vocal training and group performances.",
        "moderator": "Mr. Denver Martin",
        "meeting_dates": "Tuesdays and Thursdays (3:00 PM - 4:00 PM)",
        "location": "Music Room",
        "members": 42
    },
    "Marching Band Club": {
        "name": "Marching Band Club",
        "description": "A club for students interested in playing musical instruments and performing in parades and school events.",
        "moderator": "Mr. Emilio Alumno",
        "meeting_dates": "Mondays, Wednesdays, Fridays (3:00 PM - 5:00 PM)",
        "location": "Marching Band Room",
        "members": 30
    },
    "Dance Club": {
        "name": "Dance Club",
        "description": "A club that encourages students to express themselves through various dance styles and choreography.",
        "moderator": "Mr. Alfred Cases",
        "meeting_dates": "Tuesdays and Thursdays (3:00 PM - 4:30 PM)",
        "location": "Theatro Preziosa",
        "members": 25
    },
    "Basketball Club": {
        "name": "Basketball Club",
        "description": "A sports club that promotes teamwork and physical fitness through basketball training and friendly matches.",
        "moderator": "Mr. Adrian Ruiz",
        "meeting_dates": "Mondays, Wednesdays, Fridays (4:00 PM - 6:00 PM)",
        "location": "Quadrangle",
        "members": 16
    },
    "Volleyball Club": {
        "name": "Volleyball Club",
        "description": "A club that focuses on developing volleyball skills and fostering sportsmanship among students.",
        "moderator": "Mr. Adrian Ruiz",
        "meeting_dates": "Tuesdays and Thursdays (4:00 PM - 6:00 PM)",
        "location": "Quadrangle",
        "members": 23
    }
}

def displayClubInfo(e): #event to display club information based on selection
    output_div = document.getElementById("output1")
    club_select = document.getElementById("club")
    selected_club = club_select.value
    info_html = ""

    # Map dropdown values to club names
    club_map = {
        "Selectclub": None,
        "Scienceclub": "Science Club",
        "Mathclub": "Math Club",
        "Socsciclub": "Social Sciences Club",
        "Comartsclub": "Communication Arts Club",
        "COCC": "Cadet Officer Candidate Course (COCC)",
        "Gleeclub": "Glee Club",
        "Bandclub": "Marching Band Club",
        "Danceclub": "Dance Club",
        "BBallclub": "Basketball Club",
        "VBallclub": "Volleyball Club"
    }

    # Get the actual club name from the map
    if selected_club in club_map:
        club_name = club_map[selected_club]
        if club_name and club_name in club_info:
            club = club_info[club_name]
            info_html = f"""
            <div class="wrap" style="margin-bottom: 20px; border: 2px solid #165498; padding: 10px; border-radius: 8px; background-color: #FFFFFF;">
                <h4>{club['name']}</h4>
                <p><strong>Description:</strong> {club['description']}</p>
                <p><strong>Moderator:</strong> {club['moderator']}</p>
                <p><strong>Meeting Dates:</strong> {club['meeting_dates']}</p>
                <p><strong>Location:</strong> {club['location']}</p>
                <p><strong>Number of Members:</strong> {club['members']}</p>
            </div>
            """
        elif club_name is None:
            info_html = ""

    output_div.innerHTML = info_html #update the output div with club information