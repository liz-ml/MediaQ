class No:
    def __init__(self, valor):
        self.valor = valor 
        self.next = None  # aponta para o prox nó
        self.prev = None  # aponta para o nó anterior

class Playlist_Atual:
    def __init__(self):
        self.cabeca = None
        self.tail = None
        self.cursor = None  # musica tocando no momento
        self.tamanho = 0

    def add(self, track):
        # adiciona um novo nó
        novo_no = No(track)
        
         
        if self.cabeca is None: # se a playlist estiver vazia, o novo nó é ao mesmo tempo cabeça, tail e cursor
            self.cabeca = novo_no
            self.tail = novo_no
            self.cursor = novo_no  

       
        else: # se a playlist ja tiver musicas, o novo nó é add no final da lista, e o tail é atualizado
            novo_no.prev = self.tail
            self.tail.next = novo_no
            self.tail = novo_no
            
        self.tamanho += 1 # atualiza o tamanho da playlist

    def remove_at(self, pos):
        if pos < 0 or pos >= self.tamanho: # se for passada uma pos invalida, seja menor q 0 ou maior q o tamanho da playlist, da erro
            raise IndexError("Posição inválida")
        
        # como é uma lista duplamente encadeada, precisa ir sequencialmente de pos em pos até a correta em vez de ir direto
        atual = self.cabeca
        for c in range(pos):
            atual = atual.next
            
        # Proteção do cursor: Se removermos a faixa atual, o cursor desloca-se
        if self.cursor == atual:
            self.cursor = atual.next if atual.next else atual.prev

        # Ajuste de ponteiros isolando o nó 'atual'
        if atual.prev:
            atual.prev.next = atual.next
        else:
            self.cabeca = atual.next  # Era a cabeça da lista

        if atual.next:
            atual.next.prev = atual.prev
        else:
            self.tail = atual.prev    # Era a cauda (tail) da lista

        self.tamanho -= 1
        return atual.valor

    def current(self): # retorna a faixa atual (cursor), ou None se a playlist estiver vazia
        if self.cursor:
            return self.cursor.valor
        return None

    def move_next(self): # avança o cursor (musica atua) para a próxima música, se existir   
        if self.cursor and self.cursor.next:
            self.cursor = self.cursor.next
            return True
        return False

    def move_prev(self):
        if self.cursor and self.cursor.prev:
            self.cursor = self.cursor.prev
            return True
        return False

    def reset_cursor(self): # reseta a musica atual para o inicio da playlist(cabeca)
        self.cursor = self.cabeca

    def __len__(self): # metodo especial para retornar o tamanho da playlist
        return self.tamanho

    def __iter__(self): # metodo especial para tornar a playlist iterável, permitindo usar loops for diretamente sobre ela

        atual = self.cabeca
        while atual:
            yield atual.valor
            atual = atual.next