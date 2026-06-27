# MediaQ — Player de Mídia em Linha de Comando

Simulador de player de música em terminal, desenvolvido em Python. O projeto organiza uma biblioteca de faixas, playlists com lista duplamente encadeada, fila Up Next, histórico de reprodução e geração automática de playlists com Smart Shuffle.

## Funcionalidades

- **Biblioteca**: carregar faixas a partir de JSON e listar ordenadas por `id`, `rating`, `title` ou `artist`
- **Playlist**: criar playlist, adicionar/remover faixas e exibir com indicador da faixa atual (`>`)
- **Reprodução**: `play`, `next` e `prev` (a fila *Up Next* tem prioridade ao avançar)
- **Fila Up Next**: enfileirar faixas para tocar antes da sequência da playlist
- **Histórico**: registra as últimas 20 reproduções com horário
- **Smart Shuffle**: monta uma playlist priorizando faixas com maior avaliação e penalizando as tocadas recentemente
- **Persistência**: salvar e carregar o estado (playlist, cursor, fila e histórico) em JSON

## Estrutura do projeto

Para facilitar a escrita e manutenção do código, o CLI foi feito usando uma máquina de estados finita.

```
python-ufc/
main.py                 # Ponto de entrada
 ->cli.py                  # Interface de linha de comando
 ->player.py               # MediaPlayer, histórico e lógica de reprodução
 ->models.py               # Modelo Track (faixa)
 ->double_linked_list.py   # Lista duplamente encadeada (playlist)
 ->library_exemplo.json    # Biblioteca de exemplo
 ->estado.json             # Exemplo de estado salvo
 ->README.md

```

## Requisitos

- Python 3.10+
- Bibliotecas: json, collections, queue, datetime

## Como executar

No diretório do projeto:

Executar o comando `python main.py` ou `python3 main.py`

O prompt interativo será exibido:

```
mediaq>
```

Digite `help` para ver os comandos disponíveis:

## Comandos


| Comando                    | Descrição                                                      |
| -------------------------- | -------------------------------------------------------------- |
| `help`                     | Lista os comandos                                              |
| `library load <arquivo>`   | Carrega a biblioteca de um arquivo JSON                        |
| `library list`             | Lista faixas ordenadas por `id`                                |
| `library list --by rating` | Lista ordenada por avaliação (maior primeiro)                  |
| `library list --by title`  | Lista ordenada por título                                      |
| `library list --by artist` | Lista ordenada por artista                                     |
| `playlist new <nome>`      | Cria uma playlist vazia                                        |
| `playlist add <track_id>`  | Adiciona faixa ao final da playlist                            |
| `playlist remove <pos>`    | Remove faixa pela posição (base 1)                             |
| `playlist show`            | Exibe a playlist e marca a faixa atual                         |
| `play`                     | Toca a faixa no cursor da playlist                             |
| `next`                     | Próxima faixa (Up Next primeiro, depois playlist)              |
| `prev`                     | Faixa anterior na playlist                                     |
| `enqueue <track_id>`       | Coloca faixa na fila Up Next                                   |
| `queue show`               | Exibe a fila Up Next                                           |
| `history`                  | Exibe o histórico de reprodução                                |
| `smart-shuffle <n>`        | Gera playlist com `n` faixas (baseado em algoritmo específico) |
| `save <arquivo>`           | Salva estado em JSON                                           |
| `load <arquivo>`           | Carrega estado de JSON                                         |
| `quit`                     | Encerra o programa                                             |


## Formato da biblioteca (JSON)

Cada faixa deve ser um objeto com os campos abaixo. Use `library_exemplo.json` como referência:

```json
[
  {
    "id": 1,
    "title": "Águas de Março",
    "artist": "Elis Regina",
    "duration": 212,
    "rating": 5,
    "data_adicao": "2025-02-10"
  }
]
```

## Formato do estado salvo (JSON)

Arquivo gerado por `save` e lido por `load`:

```json
{
  "playlist": [1, 2, 3],
  "cursor_idx": 2,
  "up_next": [4],
  "historico": [[3, "15:09:35"], [2, "15:09:22"]]
}
```

## Estruturas de dados

- **Playlist**: lista duplamente encadeada (`Playlist_Atual` / `No`) com cursor para a faixa atual
- **Up Next**: `collections.deque` (fila FIFO)
- **Histórico**: `deque` com no máximo 20 entradas
- **Smart Shuffle**: `queue.PriorityQueue` com prioridade baseada em `rating` e penalização para faixas tocadas recentemente

