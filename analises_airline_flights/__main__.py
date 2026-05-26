import pandas

def main():
    data= pandas.read_csv("airlines_flights_data.csv")
    ##print(data.describe()) # imprime oss quartis de distriuições para cada dimensão da tabela
    ##print (data["price"].median()) # calcula a mediana para a coluna de preços
    quartis1 = data["price"].quantile(0.25)
    quartis2 = data["price"].quantile(0.5)
    lowest = data[data["price"]<quartis2 ]
    lowest = lowest [lowest["price"]>quartis1]
    ...
    


if __name__ == "__main__":
    main()
