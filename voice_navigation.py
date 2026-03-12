import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer

# load model
model = Model("model")

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def listen():

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        callback=callback):

        rec = KaldiRecognizer(model,16000)

        while True:
            data = q.get()

            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                return result["text"]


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


print("Voice system ready")

while True:

    print("Listening...")

    command = listen()

    print("You said:", command)

    location = detect_location(command)

    if location:
        print("Destination detected:", location)
    else:
        print("Location not recognized")