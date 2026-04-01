# MarketWatch-Data-Pipeline: Monitoramento de Ativos Financeiros

Este projeto estabelece um pipeline de dados robusto e modular para a coleta, transformação e persistência de indicadores financeiros (Câmbio e Criptoativos).

## 🎯 Contexto do Projeto
Empresas precisam de dados atualizados para tomada de decisão rápida. Este sistema automatiza a ingestão de cotações em tempo real, eliminando processos manuais e garantindo a integridade da informação em um banco de dados estruturado.

## 🧠 Decisões Técnicas (O diferencial de Engenharia)
* **Arquitetura Modular:** Separei o projeto em `Extract`, `Transform` e `Load`. Isso permite que o código seja escalável; se a API mudar, apenas o módulo de extração é afetado.
* **Consumo de API Real:** Utilizei a AwesomeAPI para garantir que o pipeline lide com dados dinâmicos e trate possíveis falhas de conexão (HTTP Status 200).
* **Lógica de Negócio com Pandas:** Implementei uma camada de transformação que converte tipos de dados, adiciona timestamps de auditoria e cria uma regra de status (Alta/Baixa) baseada na variação do ativo.
* **Persistência em SQL (SQLite):** Escolhi o SQLite pela sua portabilidade e eficiência em pipelines de pequeno/médio porte, demonstrando o domínio de bancos de dados relacionais e persistência via código.

## 🛠️ Stack Tecnológica
* **Python 3.11**
* **Pandas** (Transformação de dados)
* **Requests** (Ingestão via API)
* **SQLite3** (Banco de dados relacional)

## 🚀 Como este projeto agrega valor?
Ele transforma dados brutos e "sujos" da web em uma tabela limpa e pronta para ser consumida por ferramentas de BI (Power BI/Tableau) ou algoritmos de alerta de preços.