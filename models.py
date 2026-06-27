class Track: # classe para reporesentar as musicas/faixas 
    def __init__(self, id, title, artist, duration, rating, data_adicao):
        self.id = id
        self.title = title
        self.artist = artist
        self.duration = duration
        self.rating = rating
        self.data_adicao = data_adicao
    
    def formatar_duracao(self): # converte a duração em segundos para o formato minutos:segundos
        
        minutos = self.duration // 60
        segundos = self.duration % 60
        return f"{minutos}:{segundos:02d}"
