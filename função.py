def real_para_dolar(valor, cotacao):

    return valor / cotacao


def dolar_para_real(valor, cotacao):

    return valor * cotacao


def converter_moeda(valor, cotacao, tipo="real_para_dolar"):

    if tipo == "real_para_dolar":
        return real_para_dolar(valor, cotacao)
    elif tipo == "dolar_para_real":
        return dolar_para_real(valor, cotacao)
    else:
        return real_para_dolar(valor, cotacao)
