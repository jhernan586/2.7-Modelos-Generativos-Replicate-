import replicate
import os

os.environ["REPLICATE_API_TOKEN"] = "TU_TOKEN_AQUÍ"

def transcribir(audio_path):
    output = replicate.run(
        "openai/whisper:latest",
        input={"audio": open(audio_path, "rb")}
    )
    return output["transcription"]

if __name__ == "__main__":
    texto = transcribir("examples/sample_audio.wav")
    print("Transcripción:", texto)
