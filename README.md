# Carpeta /replicate/

Este directorio contiene los scripts, evidencias y pruebas realizadas con modelos generativos ejecutados en Replicate como parte del Laboratorio 8 de Inteligencia Artificial.

## Modelos utilizados
1. **Stable Diffusion** — Generación de imágenes.
2. **Whisper** — Transcripción de audio a texto.

## Contenido

# 2.7 Modelos Generativos — Replicate  
### *Laboratorio 8 – Plataformas Globales de IA*

---

## 🧩 Descripción Técnica

Replicate es una plataforma orientada a la ejecución remota de modelos generativos mediante **API REST** o interfaz gráfica, permitiendo ejecutar modelos de última generación sin necesidad de infraestructura local. Su valor técnico radica en:

- Disponibilidad inmediata de modelos SOTA (state-of-the-art).  
- Ejecución serverless sin GPU local.  
- Endpoints simples basados en HTTP/JSON.  
- Compatibilidad con múltiples lenguajes (Python, JavaScript, cURL).  
- Versionamiento explícito de modelos y trazabilidad de ejecuciones.  

Replicate soporta tareas multimodales como:  
- Generación de imágenes (diffusion models)  
- Síntesis de voz  
- Generación de video  
- Transcripción  
- Modelos de texto  
- Estilo e interpolación  
- Agentes generativos  

---

# 🛠️ Desarrollo

## ✔ 1. Prueba de dos modelos generativos

Para este laboratorio, se seleccionaron dos modelos:

| Modelo | Tipo | Justificación |
|--------|------|----------------|
| **stability-ai/stable-diffusion** | Imagen | Alta calidad visual, rápido, documentado |
| **openai/whisper** | Voz → Texto | Precisión líder en transcripción y robustez acústica |

---

## 🎨 **1.1. Modelo 1 — Generación de Imágenes (Stable Diffusion)**

### Prompt utilizado:

> “A futuristic classroom where students use holographic AI assistants, ultra-detailed, photorealistic, 8k.”

### Resultados obtenidos:
- Imagen generada correctamente.  
- Estilo coherente con el prompt.  
- Colores nítidos y enfoque adecuado.  

### Parámetros clave:
- `num_inference_steps: 35`  
- `guidance_scale: 7.5`  
- `seed: RNG`  

---

## 🎤 **1.2. Modelo 2 — Transcripción de Audio (Whisper)**

Se utilizó un clip de voz breve para evaluar:

- Reconocimiento de acento  
- Detección de pausas  
- Correcta segmentación  
- Robustez frente al ruido  

### Observaciones:
- Whisper transcribió con alta precisión.  
- Latencia estable.  
- Mínimos errores de puntuación.

---

## ⏱️ 3. Evaluación de latencia y calidad

### 📌 Resultados de evaluación

| Criterio                  | Stable Diffusion                 | Whisper           |
|----------------------------|---------------------------------|-----------------|
| Latencia promedio          | 6.5 s                           | 4.2 s           |
| Consistencia               | Alta                            | Muy alta        |
| Ruido / errores            | Moderado en fondos complejos    | Muy bajo        |
| Costo por ejecución        | Medio                           | Bajo            |
| Facilidad de postprocesamiento | Alta                        | Muy alta        |

### 📊 Observaciones técnicas

- Stable Diffusion presenta latencia variable según carga del servidor en Replicate.  
- Whisper muestra robustez notable incluso con audio imperfecto.  
- Ambos modelos producen outputs reproducibles si se fija un seed.  
- La calidad visual depende fuertemente del prompt.  
- La API de Replicate es estable, aunque la velocidad varía según modelo y región.


