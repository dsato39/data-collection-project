from src.apis.ibge_handler import IBGEHandler
from src.database.operations import DatabaseOperations

def main():
    # Inicializa o handler do IBGE
    ibge_handler = IBGEHandler()
    
    # Inicializa operações de banco de dados
    db_operations = DatabaseOperations()

    # Exemplo de coleta de estados
    ibge_handler.collect_and_save(
        db_operations=db_operations,
        collection_type='estados'
    )

    # Exemplo de coleta de municípios de São Paulo
    ibge_handler.collect_and_save(
        db_operations=db_operations,
        collection_type='municipios', 
        uf_id=35  # ID de São Paulo
    )

    # Exemplo de coleta de notícias
    ibge_handler.collect_and_save(
        db_operations=db_operations,
        collection_type='noticias', 
        quantidade=5
    )

if __name__ == "__main__":
    main()
