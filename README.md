# Security-Camera
Accesses computer camera and displayes the live recording on the screen

The program greyscales live feed image and uses a gaussian blur to distinguish it into like and dark. 

When motion crosses the feed, the application draws a rectangle around the moving object in the livestream, takes a snapshot, and sends an email notification to the user with the object highlighted by the rectangle. Press hotkey Q to escape the program

Each time the program runs, it refreshes the folder which contains the frames saved from the previous session.

To set up email notifications, enter the email address and key in the emailing.py file section labelled email inputs.
