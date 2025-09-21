from typing import List, Dict
from .connection import DatabaseConnection
from ..utils.logger import setup_logger

class DatabaseOperations:
    def __init__(self):
        """
        Inicializa as operações de banco de dados
        """
        self.db_connection = DatabaseConnection()
        self.client = self.db_connection.get_client()
        self.logger = setup_logger(__name__)

    def insert_data(self, table_name: str, data: Dict):
        """
        Insere um único registro no banco de dados
        
        :param table_name: Nome da tabela
        :param data: Dicionário com os dados
        """
        try:
            response = self.client.table(table_name).insert(data).execute()
            self.logger.info(f"Dados inseridos na tabela {table_name}")
            return response
        except Exception as e:
            self.logger.error(f"Erro ao inserir dado: {e}")
            raise

    def bulk_insert(self, table_name: str, data_list: List[Dict]):
        """
        Insere múltiplos registros no banco de dados
        
        :param table_name: Nome da tabela
        :param data_list: Lista de dicionários com os dados
        """
        try:
            # Verifica se a lista não está vazia
            if not data_list:
                self.logger.warning("Lista de dados vazia. Nenhuma inserção realizada.")
                return []

            # Realiza inserção em massa
            response = self.client.table(table_name).upsert(data_list).execute()
            
            self.logger.info(f"Inserção em massa na tabela {table_name}: {len(data_list)} registros")
            return response
        except Exception as e:
            self.logger.error(f"Erro na inserção em massa: {e}")
            raise

    def update_data(self, table_name: str, data: Dict, match_columns: List[str]):
        """
        Atualiza registros no banco de dados
        
        :param table_name: Nome da tabela
        :param data: Dicionário com os dados a atualizar
        :param match_columns: Colunas para identificar o registro
        """
        try:
            response = (
                self.client.table(table_name)
                .update(data)
                .match({col: data[col] for col in match_columns})
                .execute()
            )
            self.logger.info(f"Dados atualizados na tabela {table_name}")
            return response
        except Exception as e:
            self.logger.error(f"Erro ao atualizar dado: {e}")
            raise

    def delete_data(self, table_name: str, match_conditions: Dict):
        """
        Exclui registros do banco de dados
        
        :param table_name: Nome da tabela
        :param match_conditions: Condições para exclusão
        """
        try:
            response = (
                self.client.table(table_name)
                .delete()
                .match(match_conditions)
                .execute()
            )
            self.logger.info(f"Dados excluídos da tabela {table_name}")
            return response
        except Exception as e:
            self.logger.error(f"Erro ao excluir dado: {e}")
            raise

    def get_data(self, table_name: str, filters: Dict = None, limit: int = None):
        """
        Recupera dados do banco de dados
        
        :param table_name: Nome da tabela
        :param filters: Filtros para busca
        :param limit: Limite de registros
        :return: Dados recuperados
        """
        try:
            query = self.client.table(table_name).select("*")
            
            # Aplica filtros se existirem
            if filters:
                query = query.filter(filters)
            
            # Aplica limite se especificado
            if limit:
                query = query.limit(limit)
            
            response = query.execute()
            
            self.logger.info(f"Dados recuperados da tabela {table_name}")
            return response.data
        except Exception as e:
            self.logger.error(f"Erro ao recuperar dados: {e}")
            raise
