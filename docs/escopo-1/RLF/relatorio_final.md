# Relatório final | Observatório Climático Local

Projeto Integrador Extensionista II — Ciência de Dados

## Problema e público

O projeto organiza dados meteorológicos históricos do Ipiranga, São Paulo/SP, para apoiar a leitura de informações sobre chuva e temperatura por estudantes e educadores da comunidade local. O recorte compreende 1 a 30 de setembro de 2026, nas coordenadas -23.59139, -46.60778 e no fuso America/Sao_Paulo.

## Implementação

A coleta utiliza Python e Requests para consultar a API histórica da Open-Meteo. O JSON original é preservado com metadados e hash SHA-256. O pandas converte e valida as séries, que são armazenadas no DuckDB na tabela clima_diario, com data como chave primária. A carga atualiza registros existentes sem duplicá-los. As consultas SQL alimentam os indicadores e o painel em Streamlit, com gráficos de temperatura e precipitação e tabela diária. O GitHub Actions automatiza testes, coleta, tratamento e relatório técnico.

## Qualidade e resultados

Os arquivos versionados registram 30 datas, cobertura temporal de 100%, nenhuma duplicidade, dia faltante, inconsistência ou valor nulo nas três variáveis. Ausências, quando presentes, são mantidas como NULL.

| Indicador | Resultado |
| --- | --- |
| Maior temperatura máxima | 32,4 °C em 29/09/2026 |
| Precipitação acumulada | 244,0 mm |
| Dias com precipitação | 24 de 30 |
| Temperatura média aproximada | 18,9 °C |

A média é calculada pelas semissomas das mínimas e máximas diárias, considerando pares válidos. Os gráficos permitem observar a distribuição temporal dos registros, sem extrapolar o recorte.

## Dashboard

O painel está em [app.py](../../../app.py), seguindo o wireframe da AE2-2. As instruções para execução e reprodução estão no [README](../../../README.md).

## Devolutiva

Na semana de 16 a 22 de novembro de 2026, o Observatório Climático Local foi apresentado individualmente a uma estudante matriculada em um curso profissionalizante no Ipiranga, em São Paulo. A apresentação ocorreu durante uma conversa sobre as chuvas, seus impactos no cotidiano, a possibilidade de antecipar esses eventos e a confiabilidade das informações meteorológicas disponíveis. O projeto foi apresentado no contexto dessa discussão, que abriu espaço para abordar a diferença entre consultar dados históricos para entender o que ocorreu em um período e usar previsões para orientar decisões sobre os próximos dias.

O [registro da devolutiva e material de apoio](devolutiva.md) preserva a identidade da participante. Não houve avaliação formal de aprendizagem ou mensuração de impacto social documentada.

## Limitações e continuidade

A série meteorológica é baseada em modelos e/ou reanálise; não há comprovação de medição por estação instalada no bairro. Trinta dias não caracterizam tendências climáticas, e o histórico não substitui previsões ou alertas. A continuidade pode ampliar a série temporal, incluir outras localidades e avaliar a compreensão do público com instrumentos de feedback.

## Critérios de sucesso

Os arquivos de qualidade, consultas e indicadores documentam a cobertura das 30 datas e a produção dos três KPIs. O painel implementa os elementos previstos e a devolutiva registra a comunicação individual. A validação automatizada do painel é prevista no teste test_painel.py; a comprovação de execução depende do resultado do GitHub Actions.

## Fontes

- [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api)
- [DuckDB](https://duckdb.org/docs/stable/)
- [Streamlit](https://docs.streamlit.io/)
- [GitHub Actions](https://docs.github.com/en/actions)
