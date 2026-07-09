def es_ip_valida(ip):
    """
    Valida si una cadena de texto corresponde a una dirección IPv4 válida.
    """
    partes = ip.split('.') # Separa la cadena por los puntos
    
    if len(partes) != 4: # Verifica que contenga exactamente 4 octetos [cite: 12]
        return False
        
    for parte in partes:
        # Verifica que solo sean números y controla los ceros a la izquierda [cite: 15, 16]
        if not parte.isdigit() or (len(parte) > 1 and parte.startswith('0')):
            return False
            
        # Verifica que el valor esté en el rango de 0 a 255 [cite: 17]
        if int(parte) < 0 or int(parte) > 255:
            return False
            
    return True