import random
import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import time

# Initialize the webcam

cap = cv2.VideoCapture(0)
cap.set(3, 640)  # Set width
cap.set(4, 480)  # Set height

# Initialize hand detector with max 1 hand
detector = HandDetector(maxHands=1)

timer = 0
stateResult = False
startGame = False
scores = [0, 0]  # [AI Score, Player Score]
imgAI = None

while True:
    # Load background image
    imgBG = cv2.imread("Resources/BG.png")

    # Read frame from webcam
    success, img = cap.read()

    # Resize and crop the webcam image to fit the game area
    imgScaled = cv2.resize(img, (0, 0), None, 0.875, 0.875)
    imgScaled = imgScaled[:, 80:480]

    # Detect hand in the webcam image
    hands, img = detector.findHands(imgScaled)

    if startGame:

        # Count 2-second timer before showing result
        if stateResult is False:
            timer = time.time() - initialTime
            cv2.putText(imgBG, str(int(timer)), (605, 435),
                        cv2.FONT_HERSHEY_PLAIN, 6, (255, 0, 255), 4)

            if timer > 2:
                stateResult = True
                timer = 0

                # Generate random move for AI first
                randomNumber = random.randint(1, 3)
                aiMoves = ['rock', 'paper', 'scissors']
                imgAI = cv2.imread(f'Resources/{aiMoves[randomNumber-1]}.png', cv2.IMREAD_UNCHANGED)

                # Check player's move based on fingers
                playerMove = None
                if hands:
                    hand = hands[0]
                    fingers = detector.fingersUp(hand)

                    # Rock
                    if fingers == [0, 0, 0, 0, 0]:
                        playerMove = 1
                    # Paper
                    if fingers == [1, 1, 1, 1, 1]:
                        playerMove = 2
                    # Scissors
                    if fingers == [0, 1, 1, 0, 0]:
                        playerMove = 3

                # Display AI's move on background
                imgBG = cvzone.overlayPNG(imgBG, imgAI, (149, 310))

                # Determine winner and update scores only if player made a move
                if playerMove:
                    if (playerMove == 1 and randomNumber == 3) or \
                            (playerMove == 2 and randomNumber == 1) or \
                            (playerMove == 3 and randomNumber == 2):
                        scores[1] += 1  # Player wins

                    if (playerMove == 3 and randomNumber == 1) or \
                            (playerMove == 1 and randomNumber == 2) or \
                            (playerMove == 2 and randomNumber == 3):
                        scores[0] += 1  # AI wins

    # Place webcam feed on the game background
    imgBG[234:654, 795:1195] = imgScaled

    # Display AI's move if result is ready
    if stateResult and imgAI is not None:
        imgBG = cvzone.overlayPNG(imgBG, imgAI, (149, 310))

    # Display scores
    cv2.putText(imgBG, str(scores[0]), (410, 215),
                cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 6)
    cv2.putText(imgBG, str(scores[1]), (1112, 215),
                cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 6)

    # Show final game window
    cv2.imshow("BG", imgBG)

    # Start game on pressing 's', reset on pressing 'r'
    key = cv2.waitKey(1)
    if key == ord('s'):
        startGame = True
        initialTime = time.time()
        stateResult = False
    elif key == ord('r'):
        startGame = False
        stateResult = False
        scores = [0, 0]
    elif key == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
