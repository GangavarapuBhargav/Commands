while True:

    print("Listening...")

    command = listen()

    print("You said:",command)

    location = detect_location(command)

    if location:
        print("Destination detected:",location)

    else:
        print("Location not recognized")