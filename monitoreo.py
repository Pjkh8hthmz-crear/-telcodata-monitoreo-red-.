"""Monitoreo de red con deteccion de anomalias por puntaje Z."""
import statistics

UMBRAL_Z = 2.0  # desviaciones estandar para marcar una anomalia


def clasificar_latencia(latencia_ms):
    """Clasifica una latencia en Normal, Advertencia o Falla."""
    if latencia_ms < 100:
        return "Normal"
    elif latencia_ms <= 200:
        return "Advertencia"
    return "Falla"


def detectar_anomalias(valores, umbral=UMBRAL_Z):
    """Detecta valores atipicos mediante puntaje Z.

    Args:
        valores (list[float]): Latencias medidas en ms.
        umbral (float): Limite de desviaciones estandar.

    Returns:
        list[tuple]: Tuplas (posicion, valor, z) de las anomalias.
    """
    media = statistics.mean(valores)
    desv = statistics.stdev(valores)
    if desv == 0:
        return []
    return [(i, v, (v - media) / desv)
            for i, v in enumerate(valores, 1)
            if abs((v - media) / desv) > umbral]


if __name__ == "__main__":
    datos = [42, 45, 40, 48, 44, 43, 310, 46, 41, 47, 44]
    for pos, val, z in detectar_anomalias(datos):
        print(f"[ALERTA] Muestra {pos}: {val} ms (z = {z:.2f})")
