from conversor import converter_moeda, real_para_dolar, dolar_para_real

def main():
    print("=== Conversor de Moedas ===")
    print("1. Real para Dólar")
    print("2. Dólar para Real")
    opcao = input("Escolha uma opção (1 ou 2): ")
    
    valor = float(input("Digite o valor: "))
    cotacao = float(input("Digite a cotação do dólar: "))
    
    if opcao == "1":
        resultado = converter_moeda(valor, cotacao, "real_para_dolar")
        print(f"\nR$ {valor:.2f} equivalem a US$ {resultado:.2f}")
    elif opcao == "2":
        resultado = converter_moeda(valor, cotacao, "dolar_para_real")
        print(f"\nUS$ {valor:.2f} equivalem a R$ {resultado:.2f}")
    else:
        # Se não escolher, usa o padrão (real_para_dolar)
        resultado = converter_moeda(valor, cotacao)
        print(f"\n(Conversão padrão)")
        print(f"R$ {valor:.2f} equivalem a US$ {resultado:.2f}")

if __name__ == "__main__":
    main()
