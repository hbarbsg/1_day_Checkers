import numpy as np
import time
#Espaço Vazio
EV = ''
#Peão Branco
PB = '*'
#Peão Preto
PP = '@'
#Rainha Branca
RB = '%'
#Rainha Preta
RP = '$'

def tabuleiroInicial(n):
    if n == 0:
        tabuleiro = [[EV,PP,EV,PP,EV,PP,EV,PP],\
                     [PP,EV,PP,EV,PP,EV,PP,EV],\
                     [EV,PP,EV,PP,EV,PP,EV,PP],\
                     [EV,EV,EV,EV,EV,EV,EV,EV],\
                     [EV,EV,EV,EV,EV,EV,EV,EV],\
                     [PB,EV,PB,EV,PB,EV,PB,EV],\
                     [EV,PB,EV,PB,EV,PB,EV,PB],\
                     [PB,EV,PB,EV,PB,EV,PB,EV]]
        tabuleiro_inicial = dict([('tabuleiro',tabuleiro),('turno',1),('lado',8)])
        np.savez('jogoSalvo.npz',)
    elif n == 1:
        try:
            # O arquivo NPZ volta como um array de 0D contendo o dicionario como único objeto
            arrays = np.load('jogoSalvo.npz', allow_pickle='TRUE')
            # essa indexação retira algo do array, no caso o dicionário
            tabuleiro_inicial = arrays['valores'][()]
        except:
            print('Não há um jogo salvo')
            return False
    return tabuleiro_inicial

def abrir_estatisticas():
    try:
        arrays = np.load('estatisticas.npz', allow_pickle='TRUE')
        estatisticas = arrays['estatisticas'][()]
    except:
        estatisticas = dict([('partidas',0),('vitoriasB',0),('vitoriasP',0),('menorTB',0),('menorTP',0)])
        np.savez('estatisticas.npz',estatisticas=estatisticas)
        arrays = np.load('estatisticas.npz', allow_pickle='TRUE')
        estatisticas = arrays['estatisticas'][()]
    return estatisticas

def print_estatisticas(estatisticas):
    partidas = estatisticas['partidas']
    vitoriasB = estatisticas['vitoriasB']
    vitoriasP = estatisticas['vitoriasP']
    menorTB = (estatisticas['menorTB'])
    menorTP = (estatisticas['menorTP'])
    print(f'Total de partidas: {partidas}')
    print(f'Total de vitórias das brancas: {vitoriasB}')
    print(f'Total de vitórias das pretas: {vitoriasP}')
    print(f'Menor tempo de vitória das brancas: {int(menorTB/60)}:{menorTB%60}')
    print(f'Menor tempo de vitória das pretas: {int(menorTP/60)}:{menorTP%60}')
    return 0
        

def print_tabuleiro(valores):
    #A função que mostra o tabuleiro ao usuário
    print("      A B C D E F G H\n")
    for i in range(valores['lado']):
        print(i+1, "   |", end="")
        for j in range(valores['lado']):
            casa = valores['tabuleiro'][i][j]
            if casa == '':
                print(" |", end="")
            else:
                print(casa + "|", end="")
        print("")
        
def movimento(valores):
    
    while True:
        print(print_tabuleiro(valores))
        if valores['turno'] % 2 == 1:
            display = int((valores['turno']+1)/2)
            print(f'Turno {display} das Brancas.')
        elif valores['turno'] % 2 == 0:
            display = int(valores['turno']/2)
            print(f'Turno {display} das Pretas')
        jogada = input('Digite a jogada:')
        if tranformar_input_em_lista(jogada) == False:
            print('Erro na sintaxe da jogada.')
        elif tranformar_input_em_lista(jogada) == True:
            #Salvar tabuleiro no arquivo no formato NPZ
            np.savez('jogoSalvo.npz',valores=valores)
            return 2
        elif tranformar_input_em_lista(jogada) == 'd':
            if valores['turno'] % 2 == 1:
                print('Brancas desistiram.')
                return 1
            elif valores['turno'] % 2 == 0:
                print('Pretas desistiram.')
                return 0
        else:
            lista = tranformar_input_em_lista(jogada)
            #
            #Movimento das Brancas
            #
            if valores['turno'] % 2 == 1:
                #
                #Movimento do Peão Branco
                #
                if checar_legalidade_peca(lista[0],valores) == 1:
                    if legalidade_peao_branco(lista,valores) == False:
                        #movimento invalido
                        pass
                    else:
                        tabuleiro = valores['tabuleiro']
                        capturadas = legalidade_peao_branco(lista,valores)
                        tabuleiro[lista[0][0]][lista[0][1]] = EV
                        if lista[-1][0] == 0:
                            tabuleiro[lista[-1][0]][lista[-1][1]] = RB
                        else:
                            tabuleiro[lista[-1][0]][lista[-1][1]] = PB
                        for capturada in capturadas:
                            tabuleiro[capturada[0]][capturada[1]] = EV
                        valores['tabuleiro'] = tabuleiro
                        valores['turno'] += 1
                #
                #Movimento de uma Rainha Branca
                #
                elif checar_legalidade_peca(lista[0],valores) == 2:
                    if legalidade_rainhas(lista,valores,3) == False:
                        #movimento invalido
                        pass
                    else:
                        tabuleiro = valores['tabuleiro']
                        capturadas = legalidade_rainhas(lista,valores,3)
                        tabuleiro[lista[0][0]][lista[0][1]] = EV
                        tabuleiro[lista[-1][0]][lista[-1][1]] = RB
                        for capturada in capturadas:
                            tabuleiro[capturada[0]][capturada[1]] = EV
                        valores['tabuleiro'] = tabuleiro
                        valores['turno'] += 1
            #
            #Movimento das Pretas
            #
            elif valores['turno'] % 2 == 0:
                #
                #Movimento de um Peão Preto
                #
                
                if checar_legalidade_peca(lista[0],valores) == 3:
                    if legalidade_peao_preto(lista,valores) == False:
                        #Movimento Inválido
                        pass
                    else:
                        tabuleiro = valores['tabuleiro']
                        capturadas = legalidade_peao_preto(lista,valores)
                        tabuleiro[lista[0][0]][lista[0][1]] = EV
                        if lista[-1][0] == 7:
                            tabuleiro[lista[-1][0]][lista[-1][1]] = RP
                        else:
                            tabuleiro[lista[-1][0]][lista[-1][1]] = PP
                        for capturada in capturadas:
                            tabuleiro[capturada[0]][capturada[1]] = EV
                        valores['tabuleiro'] = tabuleiro
                        valores['turno'] += 1
                #
                #Movimento de uma Rainha Preta
                #
                elif checar_legalidade_peca(lista[0],valores) == 4:
                    if legalidade_rainhas(lista,valores,1) == False:
                        #movimento invalido
                        pass
                    else:
                        tabuleiro = valores['tabuleiro']
                        capturadas = legalidade_rainhas(lista,valores,1)
                        tabuleiro[lista[0][0]][lista[0][1]] = EV
                        tabuleiro[lista[-1][0]][lista[-1][1]] = RP
                        for capturada in capturadas:
                            tabuleiro[capturada[0]][capturada[1]] = EV
                        valores['tabuleiro'] = tabuleiro
                        valores['turno'] += 1
        qtd = quantidade_de_pecas(valores)
        if qtd[0] == 0:
            #vitoria das pretas
            print('As Brancas não possuem mais peças.')
            return 1
        elif qtd[1] == 0:
            #vitoria das Brancas
            print(quantidade_de_pecas(valores))
            print('As Pretas não possuem mais peças.')
            return 0
        
def checar_legalidade_peca(casa,valores):
    tabuleiro = valores['tabuleiro']
    peca = tabuleiro[casa[0]][casa[1]]  
    if peca == PB:
        return 1           
    elif peca == RB:
        return 2
    if peca == PP:
        return 3
    elif peca == RP:
        return 4
    else:
        return 0

def tranformar_input_em_lista(jogada):
    # Diferentes movimentos numa mesma jogada devem ser digitados nela.
    # exemplo de uma dupla captura a1c3e5
    jogada = jogada.lower()
    if jogada == 's':
        return True
    if jogada == 'd':
        return 'd'
    n1 = 0
    n2 =1
    lista = []
    if len(jogada) % 2 != 0:
        return False
    for x in range(int(len(jogada)/2)):
        #ord() transforma um caractere no numero do ASCII
        vertical = ord(jogada[n1])-97
        horizontal = ord(jogada[n2])-49    
        lista += [[horizontal,vertical]]
        n1 += 2
        n2 += 2
        if vertical < 0 or vertical > 7 or horizontal < 0 or horizontal > 7:
            return False
    return lista

def legalidade_peao_branco(lista,valores):
    capturadas = []
    for x in range(len(lista)-1):
        movimento_vertical = lista[x][0] - lista[x+1][0]
        movimento_horizontal = lista[x][1] - lista[x+1][1]
        #Movimento sem captura
        if movimento_vertical == 1:
            if movimento_horizontal == 1 or movimento_horizontal == -1:
                if checar_legalidade_peca(lista[x+1],valores) == 0:
                    return capturadas
                else:
                    return False
            else:
                return False
        #Movimento com captura        
        elif movimento_vertical == 2 and checar_legalidade_peca(lista[x+1],valores) == 0:
            capturada = [int((lista[x][0]+lista[x+1][0])/2),int((lista[x][1]+lista[x+1][1])/2)]
            if movimento_horizontal == 2 or movimento_horizontal == -2:
                if checar_legalidade_peca(capturada,valores) == 3 or checar_legalidade_peca(capturada,valores) == 4:
                    capturadas += [capturada]
                else:
                    return False
            else:
                return False             
        else:
            return False
    return capturadas

def legalidade_peao_preto(lista,valores):
    capturadas = []
    for x in range(len(lista)-1):
        movimento_vertical = lista[x][0] - lista[x+1][0]
        movimento_horizontal = lista[x][1] - lista[x+1][1]
        #Movimento sem captura
        if movimento_vertical == -1:
            if movimento_horizontal == 1 or movimento_horizontal == -1:
                if checar_legalidade_peca(lista[x+1],valores) == 0:
                    return capturadas
                else:
                    return False
            else:
                return False
        #Movimento com captura        
        elif movimento_vertical == -2 and checar_legalidade_peca(lista[x+1],valores) == 0:
            capturada = [int((lista[x][0]+lista[x+1][0])/2),int((lista[x][1]+lista[x+1][1])/2)]
            if movimento_horizontal == 2 or movimento_horizontal == -2:
                if checar_legalidade_peca(capturada,valores) == 1 or checar_legalidade_peca(capturada,valores) == 2:
                    capturadas += [capturada]
                    
                else:
                    return False
            else:
                return False             
        else:
            return False
    return capturadas
    
def legalidade_rainhas(lista,valores,n):
    capturadas = []
    for x in range(len(lista)-1):
        movimento_vertical = lista[x][0] - lista[x+1][0]
        movimento_horizontal = lista[x][1] - lista[x+1][1]
        #Movimento sem captura
        if movimento_vertical == 1 or movimento_vertical == -1:
            if movimento_horizontal == 1 or movimento_horizontal == -1:
                if checar_legalidade_peca(lista[x+1],valores) == 0:
                    return capturadas
                else:
                    return False
            else:
                return False
        #Movimento com captura        
        elif movimento_vertical == 2 or movimento_vertical == -2 and checar_legalidade_peca(lista[x+1],valores) == 0:
            capturada = [int((lista[x][0]+lista[x+1][0])/2),int((lista[x][1]+lista[x+1][1])/2)]
            if movimento_horizontal == 2 or movimento_horizontal == -2:
                if checar_legalidade_peca(capturada,valores) == n or checar_legalidade_peca(capturada,valores) == n+1:
                    capturadas += [capturada]
                else:
                    return False
            else:
                return False             
        else:
            return False
    return capturadas

def quantidade_de_pecas(valores):
    qtdB = 0
    qtdP = 0
    for i in range(valores['lado']):
        for j in range(valores['lado']):
            casa = valores['tabuleiro'][i][j]
            if casa == PB or casa == RB:
                qtdB += 1
            elif casa == PP or casa == RP:
                qtdP += 1
    return qtdB,qtdP

def main():
    #print de entrada no programa
    print('0 - Novo jogo')
    print('1 - Jogo salvo')
    print('2 - Estatísticas das partidas')
    while True:
        try:
            n = int(input('Digite a opção desejada:'))
            if n < 0 or n > 2:
                raise ValueError
        except:
            print('O valor digitado deve ser uma das opções')
        else:
            break
    if n == 0 or n == 1:
        
        valores = tabuleiroInicial(n)
        if valores == False:
            return ''
        print('Diferentes movimentos numa mesma jogada devem ser digitados nela.')
        print('exemplo de uma dupla captura a1c3e5')
        time.sleep(3)
        print('Os jogadores podem salvar a partida a qualquer momento digitando s')
        time.sleep(1.5)
        print('Um jogador pode desistir da partida digitando d')
        time.sleep(3)
        t0 = time.time()
        resultado = movimento(valores)
        t1 = time.time()
        t = int(t0 - t1)
    elif n == 2:
        #histórico de partidas
        estatisticas = abrir_estatisticas()
        print_estatisticas(estatisticas)
        return ''
    if resultado == 0:
        #vitória das brancas
        print('Vitória das Brancas')
        estatisticas = abrir_estatisticas()
        estatisticas['partidas'] += 1
        estatisticas['vitoriasB'] += 1
        if t < estatisticas['menorTB'] or estatisticas['menorTB'] == 0:
            estatisticas['menorTB'] = t
        np.savez('estatisticas.npz',estatisticas=estatisticas)
        pass
    elif resultado == 1:
        #vitória das pretas
        print('Vitória das Pretas')
        estatisticas = abrir_estatisticas()
        estatisticas['partidas'] += 1
        estatisticas['vitoriasP'] += 1
        if t < estatisticas['menorTP'] or estatisticas['menorTP'] == 0:
            estatisticas['menorTP'] = t
        np.savez('estatisticas.npz',estatisticas=estatisticas)
        pass
    
    elif resultado == 2:
        #jogo salvo
        return print('A partida foi salva.')
    return ''

if __name__ == '__main__':
    print(main())