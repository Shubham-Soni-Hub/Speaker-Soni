
import os
if __name__ == '__main__':
    print("Soni's voice,but in computer form(ye bas windows k liye h)")
    while True:
        x=input("Kya bolna h? Bol:")
        if x=="Bye":
            command = f'powershell -Command "Add-Type –AssemblyName System.Speech; ' \
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'Sayonara\')"'
            break
        command = f'powershell -Command "Add-Type –AssemblyName System.Speech; ' \
                  f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{x}\')"'
        os.system(command)