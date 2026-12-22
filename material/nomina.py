def calcular_nomina(horas, tarifa, tiene_hijos):
    if horas <= 160:
        bruto = horas * tarifa
    else:
        extra = horas - 161
        bruto = 160 * tarifa + extra * tarifa * 3 // 2
    if bruto > 2000:
        retencion = 20
    elif bruto >= 1000:
        retencion = 10
    else:
        retencion = 0
    neto = bruto - bruto * retencion // 100
    if tiene_hijos:
        neto = neto + 5
    return neto
