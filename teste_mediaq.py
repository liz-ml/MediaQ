import unittest
import os
import json
from player import MediaPlayer
from models import Track
from double_linked_list import Playlist_Atual

class TestMediaQ(unittest.TestCase):

    def setUp(self):
        """Configura o ambiente básico de teste criando instâncias e uma biblioteca fictícia."""
        self.player = MediaPlayer()
        
        # Criando faixas fictícias para alimentar a biblioteca do player
        self.track1 = Track(id=1, title="Aguas de Marco", artist="Elis Regina", duration=212, rating=5, data_adicao="2025-02-10")
        self.track2 = Track(id=2, title="Chega de Saudade", artist="Tom Jobim", duration=180, rating=4, data_adicao="2025-02-11")
        
        # Populando a biblioteca manualmente na inicialização do teste
        self.player.biblioteca = {
            1: self.track1,
            2: self.track2
        }
        self.nome_arquivo_teste = "estado_teste_automatizado.json"

    def tearDown(self):
        """Limpa arquivos residuais criados durante os testes."""
        if os.path.exists(self.nome_arquivo_teste):
            os.remove(self.nome_arquivo_teste)

    # =========================================================================
    # TESTE 1: Integração e Persistência - Salvar e Carregar Estado 
    # =========================================================================
    def test_salvar_e_carregar_estado(self):
        """Garante que a playlist e o cursor são mantidos idênticos após salvar e carregar."""
        # Configura o estado inicial da playlist do player
        self.player.adicionar_na_playlist(1)
        self.player.adicionar_na_playlist(2)
        
        # Move o cursor para a primeira música
        self.player.playlist.cursor = self.player.playlist.cabeca 
        
        # Executa o método de salvar
        self.player.salvar_estado(self.nome_arquivo_teste)
        
        # Cria uma nova instância limpa do player simulando o reinício do programa
        novo_player = MediaPlayer()
        # CRUCIAL: Carrega a biblioteca na nova instância para evitar o erro que você teve!
        novo_player.biblioteca = {1: self.track1, 2: self.track2}
        
        # Carrega o estado salvo no novo player
        novo_player.carregar_estado(self.nome_arquivo_teste)
        
        # Validações:
        # A playlist recuperada deve ter o mesmo tamanho da original
        self.assertEqual(len(novo_player.playlist), 2)
        # O cursor recuperado deve apontar corretamente para a música com ID 1
        self.assertIsNotNone(novo_player.playlist.cursor)
        self.assertEqual(novo_player.playlist.cursor.valor.id, 1)

    # =========================================================================
    # TESTE 2: Unidade - Regra de Negócio do Limite Máximo do Histórico
    # =========================================================================
    def test_limite_maximo_historico(self):
        """Garante que a estrutura baseada em deque respeita o limite de 20 faixas (Comportamento FIFO)."""
        # Adiciona 25 músicas seguidas ao histórico
        for _ in range(25):
            self.player.historico.registrar(self.track1)
            
        # O tamanho final do histórico DEVE ser travado em 20, descartando as 5 mais antigas
        self.assertEqual(len(self.player.historico.historico), 20)

    # =========================================================================
    # TESTE 3: Acessibilidade e Interface - Formatação Semântica de Strings
    # =========================================================================
    def test_acessibilidade_formatacao_duracao(self):
        """Garante que a duração é convertida em um formato textual limpo e padronizado."""
        track_caso_a = Track(id=3, title="Track Curta", artist="Artista", duration=65, rating=3, data_adicao="2025-02-12")
        track_caso_b = Track(id=4, title="Track Redonda", artist="Artista", duration=120, rating=3, data_adicao="2025-02-12")
        track_caso_c = Track(id=5, title="Track Segundos Solteiros", artist="Artista", duration=5, rating=3, data_adicao="2025-02-12")
        
        # Testando saídas com preenchimento de zeros necessários (:02d)
        self.assertEqual(track_caso_a.formatar_duracao(), "1:05")   # "1 minuto e 5 segundos"
        self.assertEqual(track_caso_b.formatar_duracao(), "2:00")   # "2 minutos redondos"
        self.assertEqual(track_caso_c.formatar_duracao(), "0:05")   # "0 minutos e 5 segundos"
        
        # Garante que não há caracteres ocultos ou quebras inválidas geradas pelo método
        self.assertTrue(track_caso_a.formatar_duracao().isprintable())

if __name__ == '__main__':
    unittest.main()