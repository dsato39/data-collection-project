import pandas as pd
from typing import Dict, List
from .base_handler import BaseAPIHandler
from ..database.operations import DatabaseOperations

class IBGEHandler(BaseAPIHandler):
    def __init__(self):
        """
        Inicializa handler para API do IBGE
        """
        super().__init__("https://servicodados.ibge.gov.br/api")

    def get_estados(self) -> List[Dict]:
        """
        Coleta dados de todos os estados brasileiros
        
        :return: Lista de estados
        """
        endpoint = "/v1/localidades/estados"
        return self._make_request(endpoint)

    def get_municipios_por_estado(self, uf_id: int) -> List[Dict]:
        """
        Coleta municípios de um estado específico
        
        :param uf_id: ID do estado
        :return: Lista de municípios
        """
        endpoint = f"/v1/localidades/estados/{uf_id}/municipios"
        return self._make_request(endpoint)

    def get_noticias(self, quantidade: int = 10) -> List[Dict]:
        """
        Coleta notícias do IBGE
        
        :param quantidade: Número de notícias a coletar
        :return: Lista de notícias
        """
        endpoint = "/v3/noticias"
        params = {"qtd": quantidade}
        data = self._make_request(endpoint, params)
        return data.get('items', [])

    def collect_and_save(self, 
                          db_operations: DatabaseOperations,
                          collection_type: str, 
                          **kwargs) -> pd.DataFrame:
        """
        Método para coletar e salvar dados
        
        :param db_operations: Operações de banco de dados
        :param collection_type: Tipo de coleta
        :param kwargs: Parâmetros adicionais
        :return: DataFrame com dados coletados
        """
        try:
            # Dicionário mapeando tipos de coleta para métodos
            collection_methods = {
                'estados': self.get_estados,
                'municipios': self.get_municipios_por_estado,
                'noticias': self.get_noticias
            }

            # Seleciona o método de coleta
            collect_method = collection_methods.get(collection_type)
            
            if not collect_method:
                raise ValueError(f"Tipo de coleta '{collection_type}' não suportado")

            # Coleta os dados
            data = collect_method(**kwargs)

            # Converte para DataFrame
            df = self.to_dataframe(data)

            # Salva no banco de dados
            db_operations.bulk_insert(
                table_name=f"ibge_{collection_type}", 
                data_list=df.to_dict('records')
            )

            self.logger.info(f"Coleta de {collection_type} concluída com sucesso")
            return df

        except Exception as e:
            self.logger.error(f"Erro na coleta e salvamento de dados: {e}")
            raise
