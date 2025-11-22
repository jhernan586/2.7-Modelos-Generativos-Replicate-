

## 🧵 **2.1. Script para generación de imágenes**


import replicate
import os

os.environ["REPLICATE_API_TOKEN"] = "TU_TOKEN_AQUÍ"

def generar_imagen(prompt):
    output = replicate.run(
        "stability-ai/stable-diffusion:db21e45ed86daa55f4a5c6b38b8e647d18e6c46b1511f07e5b7a5d76cfbcdfc1",
        input={
            "prompt": prompt,
            "num_inference_steps": 35,
            "guidance_scale": 7.5
        }
    )
    return output

if __name__ == "__main__":
    imagen = generar_imagen("A futuristic classroom with holographic AI assistants")
    print("Imagen generada:", imagen)
