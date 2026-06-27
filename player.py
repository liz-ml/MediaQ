from collections import deque
import datetime
import json
from queue import PriorityQueue
from double_linked_list import Playlist_Atual, No  # importando a classe Playlist_Atual e No do arquivo double_linked_list.py
from models import Track # importando a classe Track do arquivo models.py

class Historico:
    def __init__(self):
        self.historico = deque(maxlen=20) #indica que o tamanho max do histórico é 20, conforme documento

    def registrar(self, track):  # registra a faixa tocada no histórico, armazenando o ID da faixa e o timestamp
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.historico.appendleft((track.id, timestamp))

    def obter_recentes(self): # retorna os IDs das últimas 5 faixas tocadas, para o smart shuffle usar como referência
        return [item[0] for item in list(self.historico)[:5]]

    def exportar_dados(self): # retorna uma playlist do histórico em formato de tuplas para ser salva em JSON
        return list(self.historico)

    def importar_dados(self, lista_dados): # recarrega os dados vindos do json para o formato de deque do histórico
        self.historico = deque(lista_dados, maxlen=20)

    def clear(self): # limpa o histórico, esvaziando o deque
        self.historico.clear()


class MediaPlayer:  #classe principal do player, que gerencia a biblioteca, playlist, fila up next e histórico
    def __init__(self):
        self.biblioteca = {}
        self.playlist = Playlist_Atual()
        self.up_next = deque()  # fila up next
        self.historico = Historico()

    def carregar_biblioteca(self, faixas): # função para carregar a biblioteca a partir de um dicionário de faixas, convertendo cada dicionário em um objeto Track e armazenando na biblioteca do player
        self.biblioteca.clear()
        for c in faixas:
            track = Track(
                c["id"],
                c["title"],
                c["artist"],
                int(c["duration"]),
                int(c["rating"]),
                c["data_adicao"]
            )
            self.biblioteca[track.id] = track

    def listar_biblioteca_ordenada(self, criterio): # função para listar a biblioteca ordenada pelo criterio passado, seja rating, titulo ou artista
        faixas = list(self.biblioteca.values())
        if criterio == "rating":
            faixas.sort(key=lambda x: x.rating, reverse=True)
        elif criterio == "title":
            faixas.sort(key=lambda x: x.title)
        elif criterio == "artist":
            faixas.sort(key=lambda x: x.artist)
        else:
            faixas.sort(key=lambda x: x.id)
        return faixas
        
    def adicionar_na_playlist(self, track_id): # função para adicionar uma msc a playlist a partir do ID dela, verificando se já existe ou não na biblioteca
            track = self.biblioteca[track_id]
            self.playlist.add(track)
            return True

    def remover_da_playlist(self, pos): # remove a faixa da playlist a partir da posição dela
        return self.playlist.remove_at(pos)
    
    def enfileirar_up_next(self, track_id):
        if track_id in self.biblioteca:
            track = self.biblioteca[track_id]
            self.up_next.append(track)
            return True
        return False
    
    def play(self): # função para iniciar a reprodução, verificando se a playlist está vazia ou não
        if self.playlist.current():
            self.tocar_faixa(self.playlist.current())
        else:
            print("Playlist vazia.")
    
    def tocar_faixa(self, track): # simula a faixa sendo tocada, imprimindo as info no console
        print(f">>> Tocando: \"{track.title}\" {track.artist} (Duração: {track.formatar_duracao()}s)")
        self.historico.registrar(track)

    def next(self):  # pula para a prox musica, verificando a fila up next primeiro
        if self.up_next:
            proxima_faixa = self.up_next.popleft()
            self.tocar_faixa(proxima_faixa)
        elif self.playlist.move_next():
            self.tocar_faixa(self.playlist.current())
        else:
            print("Fim da playlist.")
    
    def prev(self):  # volta para a msc anteriorm, verificando se o cursor da playlist pode ser movido para trás
        if self.playlist.move_prev():
            self.tocar_faixa(self.playlist.current())
        else:
            print("Início da playlist.")

    def smart_shuffle(self, n):
        pq = PriorityQueue()
        historico_recente = self.historico.obter_recentes(5)

        for track in self.biblioteca.values():  # smart shuffle seguindo sugestão do doc
            prioridade = -(track.rating * 10)
            if track.id in historico_recente:
                posicao = historico_recente.index(track.id)
                prioridade += (5 - posicao)
            pq.put((prioridade, track.id))

        self.playlist = Playlist_Atual()
        limite = min(n, len(self.biblioteca))
        for c in range(limite):
            c, track_id = pq.get()
            self.playlist.add(self.biblioteca[track_id])

    def salvar_estado(self, caminho_arquivo):  # salva o estado atual do player em um JSON (playlist, pos do cursor, fila up next e histórico)
        faixa_atual = self.playlist.current()
        cursor_id = faixa_atual.id if faixa_atual else None
        
        estado = {
            "playlist": [f.id for f in self.playlist],
            "cursor_idx": cursor_id,
            "up_next": [f.id for f in self.up_next],
            "historico": self.historico.exportar_dados()
        }
        with open(caminho_arquivo, "w", encoding="utf-8") as f:
            json.dump(estado, f)

    def carregar_estado(self, caminho_arquivo):  # carrega o estado de um JSON salvo pelo método salvar_estado
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            estado = json.load(f)
        
        self.playlist = Playlist_Atual()
        for t_id in estado["playlist"]:
            self.playlist.add(self.biblioteca[t_id])
        
        if estado["cursor_idx"] is not None:
            atual = self.playlist.cabeca
            while atual and atual.valor.id != estado["cursor_idx"]:
                atual = atual.next
            self.playlist.cursor = atual
        
        self.up_next.clear()
        for t_id in estado["up_next"]:
            self.up_next.append(self.biblioteca[t_id])
        
        self.historico.importar_dados(estado["historico"])