# Quest-o-6-fun-o

def real_para_dolar(valor, cotacao):
    """
    Converte valor de Real para Dólar.
    
    Args:
        valor (float): Valor em reais
        cotacao (float): Cotação do dólar
    
    Returns:
        float: Valor convertido em dólares
    """
    return valor / cotacao


def dolar_para_real(valor, cotacao):
    """
    Converte valor de Dólar para Real.
    
    Args:
        valor (float): Valor em dólares
        cotacao (float): Cotação do dólar
    
    Returns:
        float: Valor convertido em reais
    """
    return valor * cotacao


def converter_moeda(valor, cotacao, tipo="real_para_dolar"):
    """
    Converte moeda entre Real e Dólar.
    
    Args:
        valor (float): Valor a ser convertido
        cotacao (float): Cotação do dólar
        tipo (str): Tipo de conversão - "real_para_dolar" (padrão) ou "dolar_para_real"
    
    Returns:
        float: Valor convertido
    """
    if tipo == "real_para_dolar":
        return real_para_dolar(valor, cotacao)
    elif tipo == "dolar_para_real":
        return dolar_para_real(valor, cotacao)
    else:
        return real_para_dolar(valor, cotacao)
