from dataclasses import dataclass, asdict
import json

@dataclass
class ValidarClientesDescuentos:
    nombre: str
    tipo_cliente: str
    monto_original: float
    descuento_aplicado: float
    monto_descuento: float
    envio_gratis: bool
    total_a_pagar: float

def preguntar(txt, opciones=None):
    while True:
        r = input(txt).strip()
        if not opciones or r in opciones:
            return r
        print(f"Las unicas opciones que podemos ingresar son: {', '.join(opciones)}")

def main():
    print("SISTEMA DE VENTAS Analisis de sistemas")
    nombre = input("Ingrese nombre del cliente: ").strip()
    tipo = preguntar("¿El cliente es frecuente? (S = Si / N = No): ", opciones=["S", "N"])
    while True:
        try:
            monto = float(input("Ingrese el monto de la compra realizada: "))
            if monto >= 0:
                break
        except ValueError:
            pass
        print("Ingrese un monto numerico valido (ejemplo: 750.50).")

    es_frecuente = (tipo == "S")
    porcentaje_descuento = 0.0
    envio_gratis = False

    if monto > 500:
        envio_gratis = True
    if es_frecuente and monto > 1000:
        porcentaje_descuento = 0.15
    elif es_frecuente:
        porcentaje_descuento = 0.10
    
    valor_descuento = monto * porcentaje_descuento
    total = monto - valor_descuento

    resultado = ValidarClientesDescuentos(
        nombre=nombre,
        tipo_cliente="ES un cliente frecuente" if es_frecuente else "No es cliente frecuente",
        monto_original=monto,
        descuento_aplicado=porcentaje_descuento,
        monto_descuento=valor_descuento,
        envio_gratis=envio_gratis,
        total_a_pagar=total
    )

    print("\n--- RESUMEN DE LA VENTA ---")
    print(f"Cliente: {resultado.nombre}")
    print(f"Tipo: {resultado.tipo_cliente}")
    print(f"Descuento aplicado: {resultado.descuento_aplicado * 100}%")
    print(f"¿Tiene envío gratis?: {'SÍ' if resultado.envio_gratis else 'NO'}")
    print(f"TOTAL A PAGAR: Q{resultado.total_a_pagar:.2f}")

    with open("resultado_venta.json", "w", encoding="utf-8") as f:
        json.dump(asdict(resultado), f, ensure_ascii=False, indent=4)
    print("\n* Los datos se han guardado en 'resultado_venta.json'")

if __name__ == "__main__":
    main()