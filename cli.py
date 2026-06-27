import json
from player import MediaPlayer  # importa a classe MediaPlayer do arquivo player.py
from double_linked_list import Playlist_Atual # importa a classe Playlist_Atual do arquivo double_linked_list.py

def run_cli():
    player = MediaPlayer()
    prompt = "mediaq> "

    while True:
        try:
            entrada = input(prompt).strip().split()
            if not entrada:
                continue

            # utilizei uma máquina de estados para facilitar a leitura e manutenção do código
            match entrada:
                case ["quit"]:
                    break

                case ["help"]:
                    print("Comandos: library load/list, playlist new/add/remove/show, play, next, prev, enqueue, queue show, history, smart-shuffle, save, load, quit")

                # comandos da biblioteca
                case ["library", "load", arquivo]:
                    with open(arquivo, "r", encoding="utf-8") as f:
                        player.carregar_biblioteca(json.load(f))
                    print(f"Biblioteca carregada: {len(player.biblioteca)} faixas.")

                case ["library", "list", *opcoes]:
                    criterio = opcoes[opcoes.index("--by") + 1] if "--by" in opcoes else "id"
                    for f in player.listar_biblioteca_ordenada(criterio):
                        print(f"{f.id}. {f.title} - {f.artist} (Rating: {f.rating})")

                # comandos da playlist
                case ["playlist", "new", nome]:
                    player.playlist = Playlist_Atual()
                    print(f"Playlist '{nome}' criada.")

                case ["playlist", "add", track_id]:
                    if not player.adicionar_na_playlist(int(track_id)):
                        print("Erro: Faixa não encontrada.")

                case ["playlist", "remove", pos]:
                    removida = player.remover_da_playlist(int(pos))
                    print(f"Removida: {removida.title}")

                case ["playlist", "show"]:
                    atual = player.playlist.cabeca
                    idx = 1
                    while atual:
                        cursor = "> " if player.playlist.cursor == atual else "  "
                        f = atual.valor
                        print(f"{cursor}{idx}. {f.title} - {f.artist} ({f.formatar_duracao()})")
                        atual = atual.next
                        idx += 1

                # comandos de reprodução
                case ["play"]:
                    player.play()

                case ["next"]:
                    player.next()

                case ["prev"]:
                    player.prev()

                # comandos da fila up next e histórico
                case ["enqueue", track_id]:
                    if not player.enfileirar_up_next(int(track_id)):
                        print("Erro: Faixa não encontrada.")

                case ["queue", "show"]:
                    for idx, f in enumerate(player.up_next, 1):
                        print(f"{idx}. {f.title} - {f.artist}")

                case ["history"]:
                    for track_id, timestamp in player.historico.historico:
                        if track_id in player.biblioteca:
                            f = player.biblioteca[track_id]
                            print(f"[{timestamp}] {f.title} - {f.artist}")

                # comandos de shuffle, salve e load
                case ["smart-shuffle", n]:
                    player.smart_shuffle(int(n))
                    print(f"Smart Shuffle gerado com {n} faixas.")

                case ["save", arquivo]:
                    player.salvar_estado(arquivo)
                    print("Estado saved com sucesso.")

                case ["load", arquivo]:
                    player.carregar_estado(arquivo)
                    print("Estado carregado com sucesso.")

                # caso o comando não seja reconhecido ou haja erro de sintaxe
                case _:
                    print("Comando desconhecido ou erro de sintaxe.")

        # tratamento de erros

        except IndexError:
            print("Erro: Faltam argumentos para este comando.")
        except ValueError:
            print("Erro: Argumento numérico inválido.")
        except Exception as e:
            print(f"Erro de Execução: {e}")