"""
PROBLEMA 3: RECONOCIMIENTO DE PATRONES
Usamos expresiones regulares (regex) para identificar patrones
"""

import re


def es_notacion_cientifica(texto):
    """
    Notación científica: número × 10^potencia
    Ejemplos: 1.23e-10, -4.5E+15, 3e8
    """
    patron = r'^[+-]?(\d+\.?\d*|\.\d+)[eE][+-]?\d+$'
    return bool(re.match(patron, texto))


def es_direccion_ip(texto):
    """
    Dirección IP: 4 números de 0-255 separados por puntos
    Ejemplos: 192.168.1.1, 8.8.8.8
    """
    partes = texto.split('.')
    
    # Debe tener 4 partes
    if len(partes) != 4:
        return False
    
    # Cada parte debe ser número entre 0-255
    for parte in partes:
        if not parte.isdigit():
            return False
        if not (0 <= int(parte) <= 255):
            return False
    
    return True


def es_correo_valido(texto):
    """
    Correo electrónico: usuario@dominio.extensión
    Ejemplos: usuario@ejemplo.com, nombre.apellido@empresa.co.uk
    """
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(patron, texto))


# PROGRAMA PRINCIPAL
print("\n=== PROBLEMA 3: RECONOCIMIENTO DE PATRONES ===")

ejemplos = [
    # Notación científica
    "1.23e-10", "3E8", "notacion_invalida",
    # Direcciones IP
    "192.168.1.1", "300.400.500.600", "google.com",
    # Correos electrónicos
    "usuario@ejemplo.com", "correo_invalido", "nombre@empresa.co.uk"
]

for ejemplo in ejemplos:
    print(f"\n'{ejemplo}':")
    print(f"  Científica: {es_notacion_cientifica(ejemplo)}")
    print(f"  IP: {es_direccion_ip(ejemplo)}")
    print(f"  Correo: {es_correo_valido(ejemplo)}")
