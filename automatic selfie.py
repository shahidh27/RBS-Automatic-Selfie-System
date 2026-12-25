import cv2
import os
import time
import threading
import speech_recognition as sr
import pyttsx3

# Create selfie folder
os.makedirs("selfies", exist_ok=True)

# Face detection
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)


# Voice response
def speak(text):
    print("R.B.S:", text)

    engine = pyttsx3.init()
    engine.setProperty("rate", 160)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


# Voice recognition
def listen():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=6,
                phrase_time_limit=5
            )

        command = recognizer.recognize_google(audio)
        print("You said:", command)

        return command.lower()

    except sr.UnknownValueError:
        return ""

    except sr.WaitTimeoutError:
        return ""

    except Exception as error:
        print("Voice error:", error)
        return ""


# Take one selfie
def capture_selfie():

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        speak("Camera not available")
        return None

    speak("Get ready for your selfie")

    start = time.monotonic()
    photo = None

    while True:

        success, frame = camera.read()

        if not success:
            break

        # Mirror camera
        frame = cv2.flip(frame, 1)

        # Clean photo without text
        clean_frame = frame.copy()

        gray = cv2.cvtColor(
            frame, cv2.COLOR_BGR2GRAY
        )

        faces = face_detector.detectMultiScale(
            gray, 1.1, 5
        )

        elapsed = time.monotonic() - start
        remaining = max(0, 3 - int(elapsed))

        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0), 2
            )

        if len(faces) == 0:

            start = time.monotonic()

            message = "Face not detected"

        else:

            message = f"Get ready: {remaining}"

        cv2.putText(
            frame,
            message,
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "R.B.S Selfie System",
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow("RBS Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        # Capture when countdown finishes
        if elapsed >= 3 and len(faces) > 0:

            photo = clean_frame

            break

    camera.release()
    cv2.destroyAllWindows()

    return photo


# Display photo while listening
def preview_photo(photo):

    result = {"command": ""}

    def voice_task():
        result["command"] = listen()

    worker = threading.Thread(
        target=voice_task,
        daemon=True
    )

    worker.start()

    while worker.is_alive():

        cv2.imshow(
            "Your Captured Selfie",
            photo
        )

        key = cv2.waitKey(30) & 0xFF

        if key == ord("n"):
            result["command"] = "next"
            break

        elif key == ord("r"):
            result["command"] = "retake"
            break

        elif key == ord("q"):
            result["command"] = "finish"
            break

    cv2.destroyAllWindows()

    return result["command"]


# Save photo
def save_photo(photo):

    filename = (
        "selfies/selfie_"
        + str(time.time_ns())
        + ".jpg"
    )

    cv2.imwrite(filename, photo)

    print("Photo saved:", filename)


# Selfie session
def selfie_session():

    count = 0

    while True:

        photo = capture_selfie()

        if photo is None:
            speak("Selfie not captured")
            return

        speak("Selfie captured")

        while True:

            speak(
                "Say next, retake or finish"
            )

            command = preview_photo(photo)

            # Retake same photo
            if (
                "retake" in command
                or "again" in command
            ):

                speak("Taking another selfie")

                break

            # Save and take next
            elif (
                "next" in command
                or "ok" in command
                or "okay" in command
            ):

                save_photo(photo)

                count += 1

                speak("Photo saved")

                break

            # Save and finish
            elif (
                "finish" in command
                or "stop" in command
                or "done" in command
            ):

                save_photo(photo)

                count += 1

                speak(
                    f"{count} selfies saved. "
                    "Session completed"
                )

                return

            else:

                speak(
                    "Sorry, I did not understand"
                )


# Main program
def main():

    print("=" * 45)
    print(" R.B.S AUTOMATIC SELFIE SYSTEM V2.0")
    print(" Voice Controlled Computer Vision")
    print("=" * 45)

    speak(
        "R B S system activated. "
        "I am listening"
    )

    while True:

        command = listen()

        clean = command.replace(".", "")
        clean = clean.replace(" ", "")

        # Wake word
        if "rbs" in clean:

            speak("Yes, tell me")

            command = listen()

        # Selfie command
        if (
            "selfie" in command
            or "photo" in command
            or "picture" in command
        ):

            selfie_session()

            speak("I am ready")

        # Exit command
        elif (
            "exit" in command
            or "shutdown" in command
            or "goodbye" in command
        ):

            speak("System shutting down")

            break

        elif command != "":

            print("Waiting for selfie command")


if __name__ == "__main__":
    main()
