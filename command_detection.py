locations = {

"reception":"reception",

"robotics lab":"robotics_lab",

"washroom":"washroom"

}

def detect_location(command):

    for key in locations:

        if key in command:
            return locations[key]

    return None
