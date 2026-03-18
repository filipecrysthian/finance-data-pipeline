# Finance Data Pipeline

Projeto de Engenharia de Dados para ingestão, transformação e análise de dados financeiros.

## Objetivo
Consumir dados de uma API financeira, armazenar na camada raw e transformar os dados para uma camada silver usando PySpark.

## Arquitetura
API → Raw CSV → PySpark → Silver Parquet

## Tecnologias
- Python
- Pandas
- Requests
- PySpark
- Parquet

## Estrutura do projeto
- `app/ingestion`: scripts de ingestão
- `app/processing`: scripts de transformação
- `data/raw`: dados brutos
- `data/silver`: dados tratados
- `sql`: consultas analíticas

## Próximos passos
- criar camada gold
- adicionar mais ativos
- criar consultas analíticas em SQL
- evoluir para armazenamento em nuvem