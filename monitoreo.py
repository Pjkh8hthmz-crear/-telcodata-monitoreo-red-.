"""Monitoreo de red con deteccion de anomalias - Nexus Connect."""
import statistics


def clasificar_latencia(latencia_ms):
    """Clasifica una latencia en Normal, Advertencia o Falla."""
    if latencia_ms < 100:
        return "Normal"
    elif latencia_ms <= 200:
        return "Advertencia"
    return "Falla"


if __name__ == "__main__":
    for valor in [45, 120, 250]:
        print(valor, clasificar_latencia(valor))
