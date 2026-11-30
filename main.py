# título - Sistema de vendas 
# Seção Cadastrar Vendas 
    # Campo Data
    # Campo Vendedor - Ana, Bruno, Carla
    # Campo Produto - Notebook, Fone, Celular
    # Campo Quantidade 
    # Campo Valor 
    # Botão Cadastrar Venda
        # When click button - > Adicionar a venda na tabela 
# Seção vendas Cadastradas
    # Card/Métrica -> Faturamento Total 
    # Gráfico de Barra/Coluna -> Venda por vendedor 
    # Gráfico de Pizza - Venda por produto 

# Passo 1: Criar a tela do sistema
# Passo 2: Criar o formulário de cadastro
# Passo 3: Salvar a venda na base de dados
# Passo 4: Mostrar a base de dados na tela
# Passo 5: Criar o dashboard com os gráficos 


# pip install streamlit pandas plotly
import streamlit as st
import pandas as pd
import plotly.express as px 

# carregar base de vendas 
tabela_vendas = pd.read_csv("vendas.csv")

st.write("# Sistema de Vendas")

# Seção Cadastrar Vendas 
st.sidebar.write("## Cadastrar Vendas") 

data = st.sidebar.date_input("Data",)
vendedor = st.sidebar.selectbox("Vendedor", ["Ana", "Bruno", "Carla"])
produto = st.sidebar.selectbox("Produto", ["Notebook", "Celular", "Fone"])
quantidade = st.sidebar.number_input("Quantidade", step=1)
valor = st.sidebar.number_input("Valor")

button_cadastrar = st.sidebar.button("Cadastrar Venda")


if valor == 0 or quantidade == 0 or vendedor == "" or data is None:
        st.warning("Por favor preencha todos os campos corretamente")
else:
     nova_venda = [str(data), vendedor, produto, quantidade, valor]
     ultima_linha = len(tabela_vendas) 
     tabela_vendas.loc[ultima_linha] = nova_venda
     tabela_vendas.to_csv("vendas.csv", index=False)
     st.success("Venda cadastrada!")

# Seção de visualizar vendas 
st.write("## Vendas Cadastradas")
st.dataframe(tabela_vendas)

#Seção de Dashboard 
st.write ("## Dashboard")

# Card/Métrica -> Faturamento Total
faturamento = tabela_vendas["valor"].sum()
st.metric("Faturamento Total", f"R$ {faturamento}")


# Gráfico de Barra/Coluna -> Venda por vendedor 
grafico1 = px.bar (tabela_vendas, x="vendedor", y="valor", color="produto")
st.plotly_chart(grafico1)

 # Gráfico de Pizza - Venda por produto 
grafico2 = px.pie(tabela_vendas, names="produto", values="valor" )
st.plotly_chart(grafico2)

#1:27