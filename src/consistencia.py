import json
import time

from prompts.banco import BANCO_DE_PROMPTS
from consumir_gemini import (
    MODELO,
    armar_peticion,
    enviar_peticion,
    extraer_texto,
    parsear_respuesta_json,
)

registro = {}

try:
    for prompt in BANCO_DE_PROMPTS:
        exitos = 0
        intentos = 3  # Número de intentos por prompt
        for intento in range(intentos):
            # 1. Todo el flujo del intento va DENTRO del try
            try:
                url, body = armar_peticion(
                    prompt["ejemplo_usuario"], 
                    MODELO, 
                    prompt["system_instructions"], 
                    prompt.get("response_schema") #por si algún prompt futuro en banco.py no define esquema
                )
                respuesta = enviar_peticion(url, body)
                texto = extraer_texto(respuesta)    
                datos_formateados = parsear_respuesta_json(texto, prompt["claves_esperadas"])
                exitos += 1
                print(f"Intento {intento + 1} para prompt '{prompt['nombre']}' ")
                print("Respuesta exitosa:", datos_formateados)
            except (ValueError, RuntimeError, KeyError) as e:
                print(f"Intento {intento + 1} para prompt '{prompt['nombre']}' falló: {e}")
                # Si el servidor está saturado (503) o hay límite de cuota (429), esperamos un poco más
                if "503" in str(e) or "429" in str(e):
                    time.sleep(3)
            time.sleep(1.5)  # Pausa de 1.5 segundo entre intentos para evitar sobrecarga
        
        
        print(f"Prompt '{prompt['nombre']}' tuvo {exitos} respuestas exitosas de {intentos} intentos.")
        print("="*70)
        registro[prompt['nombre']] = {"exitos": exitos, "intentos": intentos}
    # Guardar el registro en un archivo JSON
    with open("src/prompts/registro_resultados.json", "w", encoding="utf-8") as archivo:
        json.dump(registro, archivo, indent=2, ensure_ascii=False)

except (ValueError, KeyError) as e:
    nombre_actual = prompt.get("nombre", "desconocido") if "prompt" in locals() else "desconocido"
    print(f"Error al procesar el prompt '{nombre_actual}': {e}")
    #Si ocurriera un ValueError o KeyError antes de que prompt exista, prompt['nombre'] lanzaría un NameError/UnboundLocalError
    #con esto se evita que el script se detenga y se pueda registrar el error en el log de resultados.
    



      