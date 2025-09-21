import requests
import pandas as pd
from typing import Dict, List, Any
from ..utils.logger import setup_logger

class BaseAPIHandler:
    def __init__(self, base_url: str):
        """
        Inicializa handler base para APIs
        
        :param base_url: URL base da API
        """
        self.base_url = base_url
        self.logger = setup_logger(__name__)

    def _make_request(self, 
                      endpoint: str, 
                      params: Dict = None, 
                      method: str = 'get') -> List[Dict]:
        """
        Método genérico para fazer requisições
        
        :param endpoint: Endpoint específico
        :param params: Parâmetros da requisição
        :param method: Método HTTP (get, post, etc)
        :return: Dados da requisição
        """
        try:
            full_url = f"{self.base_url}{endpoint}"
            
            if method.lower() == 'get':
                response = requests.get(full_url, params=params)
            elif method.lower() == 'post':
                response = requests.post(full_url, json=params)
            else:
                raise ValueError(f"Método {method} não suportado")
            
            response.raise_for_status()
            return response.json()
        
        except requests.RequestException as e:
            self.logger.error(f"Erro na requisição: {e}")
            return []

    def to_dataframe(self, data: List[Dict]) -> pd.DataFrame:
        """
        Converte dados para DataFrame
        
        :param data: Lista de dicionários
        :return: DataFrame
        """
        return pd.DataFrame(data)
