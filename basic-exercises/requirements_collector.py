from dataclasses import dataclass, asdict
import json

@dataclass 
class Req:
    tipo: str #Funcional / No funcional
    descripcion: str
    prioridad: str # Must/Should/Could/Won't

def preguntar(txt, opciones=None):
    while True: 
        r = input(txt).strip()
        if not opciones or r in opciones:
            return r
        print (f"opciones Validas {', '.join(opciones)}")
def main():
    print("===Prueba de Entrevista===")
    sistema = input("1. Nombre del sistema/proyecto: ").strip()

    stakeholders = input("2. Ingresar nombre de quienes usaran el sistema (separar por comas)").strip().split(",")
    stakeholders = [s.strip() for s in stakeholders if s.strip()]

    reqs = []

    while True:
        try:
            n = int(preguntar("3. Cuantos requerimientos va a solicitar? (ejemplo: 3): "))
            if n > 0:
                break
        except ValueError:
            pass
        print("Ingrese un numero entero mayor que 0.")

    for i in range(n): 
        print(f"\n ---- Requerimiento #{i+1} ----")
        tipo = preguntar("Tipo (F = Funcional / N = No funcional): ", opciones = ["F", "N"])
        tipo = "Funcional" if tipo == "F" else "No Funcional"

        desc = input("Agregue descripcion clara y breve: ").strip()

        prioridad = preguntar("Prioridad (M=Must, S=Should, C=Could, W=Won't): ", opciones=["M", "S", "C", "W"])
        prioridad = {"M": "Must", "S": "Should", "C": "Could", "W": "Won't"}[prioridad]

        reqs.append(Req(tipo, desc, prioridad))

    salida = {
        "Sistema": sistema,
        "StakeHolders": stakeholders,
        "requerimientos": [asdict(r) for r in reqs]
    }   

    with open("requerimientos.json", "w", encoding = "utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)

    print("\n * Listo. Se genero: requerimientos.json")
    print(" Resumen de requerimientos")

    for r in reqs:
        print(f" -[{r.prioridad}] ({r.tipo}) ({r.descripcion})")
        
if __name__=="__main__":
        main()