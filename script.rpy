default minigame_active = False
default minigame_start_time = None
default labirinto_timer_iniciado = False 
default pode_errar = True  # Nova variável para controlar se ainda pode voltar ao início
default tentativas_laboratorio = 0
default tentativas_castelo = 0

define gui.name_text_color = "#FFFFFF"
define jogador_cor = "#4CAF50"    # Verde
define guia_cor = "#2196F3"       # Azul
define sparks_cor = "#FF9800"     # Laranja
define cientista_cor = "#9C27B0"  # Roxo
define labirinto_cor = "#F44336"  # Vermelho
define dino_cor = "#8BC34A"       # Verde claro
define ghost_cor = "#607D8B"      # Cinza azulado

define Guia = Character("Guia", color=guia_cor)
define sparks = Character("Dr. Ignátius Sparks", color=sparks_cor)
define p = Character("[jogador_nome]", color=jogador_cor)
define labirinto = Character("Voz misteriosa do Labirinto", color=labirinto_cor)
define cientista1 = Character("Cientista", color=cientista_cor)
define cientista2 = Character("Cientista", color=cientista_cor)
define dino = Character("Dinossaurinho", color=dino_cor)
define ghost = Character ("Espirito do Conhecimento", color=ghost_cor)


# Sprites dos jogadores 
image Skin1 neutral = "skin1_neutral.png"
image Skin1 happy = "skin1_happy.png"
image Skin1 sad = "skin1_sad.png"
image Skin1 confused = "skin1_confused.png"

image Skin2 neutral = "skin2_neutral.png"
image Skin2 happy = "skin2_happy.png"
image Skin2 sad = "skin2_sad.png"
image Skin2 confused = "skin2_confused.png"

image Skin3 neutral = "skin3_neutral.png"
image Skin3 happy = "skin3_happy.png"
image Skin3 sad = "skin3_sad.png"
image Skin3 confused = "skin3_confused.png"

image Skin4 neutral = "skin4_neutral.png"
image Skin4 happy = "skin4_happy.png"
image Skin4 sad = "skin4_sad.png"
image Skin4 confused = "skin4_confused.png"

# Sprites dos NPCs
image Guia neutral = "guia_neutral.png"
image Guia happy = "guia_happy.png"
image Guia sad = "guia_sad.png"

image sparks neutral = "doc_neutral.png"
image sparks happy = "doc_happy.png"
image sparks sad = "doc_sad.png"

# CIENTISTAS! 
image cientista1 neutral = "cientista1_neutral.png"
image cientista2 neutral = "cientista2_neutral.png"
image cientista2 susto = "cientista2_susto.png"
image cientista2 angry = "cientista2_angry.png"

image dino = "dino.png"
image ghost = "ghost.png"

# Fundos
image saladosportais = "saladosportais.png"
image portal = "portal.png"
image labirinto = "labirinto.png"
image labirinto_0 = "labirinto_0.png"
image labirinto_1 = "labirinto_1.png"
image labirinto_2 = "labirinto_2.png"
image labirinto_3 = "labirinto_3.png"
image labirinto_4 = "labirinto_4.png"
image labirinto_5 = "labirinto_5.png"
image lab1 = "lab1.png"
image bau1 = "bau1.png"
image bau2 = "bau2.png"
image city1 = "city1.png"
image labirintoporta = "labirintoporta.png"
image trap = "trap.png"
image lab2R = "lab2red.png"
image lab2V = "lab2green.png"
image tela_jogo_laboratorio ="tela_jogo_laboratorio.png"
image tela_jogo_castelo ="tela_jogo_castelo.png"
image fimjogo = "fimjogo_1"


#Variáveis posicionamento

transform esquerda_centro:
    xpos 400
    ypos 0.5

transform direita_centro:
    xpos 880
    ypos 0.5

transform bottom_center_fade:
    xalign 0.5
    yalign 0.9
    alpha 0.0
    linear 1.5 alpha 1.0

transform default_pos:
    xalign 0.5
    yalign 0.5

transform default_size:
    zoom 0.5

transform bottom_center:
    xalign 0.5
    yalign 0.9

# ... (outras screens existentes)

# Variáveis do jogador
default jogador_nome = ""
default jogador_skin = 0

# Variáveis de pontuação
default pontuacao_total = 0
default tempo_inicio_desafio = 0
default tentativas_labirinto = 0
default tentativas_senha = 0
default tempo_inicio_labirinto = 0

####
init python:
    import time
    # Definindo variáveis persistentes para armazenar o tempo
    if not hasattr(persistent, 'start_time') or persistent.start_time is None:
        persistent.start_time = None  # Será iniciado quando começar o jogo
    if not hasattr(persistent, 'total_play_time') or persistent.total_play_time is None:
        persistent.total_play_time = 0.0

# Transform para escurecer personagens
transform escurecer:
    matrixcolor BrightnessMatrix(-0.3)

transform normal:
    matrixcolor BrightnessMatrix(0.0)



label start:
    call escolher_personagem from _call_escolher_personagem
    jump mundo0


label escolher_personagem:
    call screen escolha_personagem
    $ jogador_nome = renpy.input("Digite seu nome:", length=20).strip()
    return


screen playtime_display():
    # Esta screen só deve aparecer durante os minijogos
    pass

# 2. CRIE uma nova screen para timer dos minijogos:

screen minigame_timer():
    zorder 100
    if minigame_active and minigame_start_time is not None:
        timer 0.1 repeat True action Function(renpy.restart_interaction)
        
        python:
            current_time = time.time()
            elapsed = current_time - minigame_start_time
            minutes = int(elapsed // 60)
            seconds = int(elapsed % 60)
            timer_text = "{:02d}:{:02d}".format(minutes, seconds)

        text timer_text:
            pos (20, 20)
            size 24
            color "#FFFFFF"
            outlines [ (1, "#000000", 0, 0) ]


screen escolha_personagem():
    tag escolha

    if jogador_skin == 1:
        add "skin1_neutral" at default_pos
    elif jogador_skin == 2:
        add "skin2_neutral" at default_pos
    elif jogador_skin == 3:
        add "skin3_neutral" at default_pos
    elif jogador_skin == 4:
        add "skin4_neutral" at default_pos

    vbox:
        align (0.5, 0.2)
        spacing 10

        text "Clique para visualizar o personagem:"
        textbutton "Personagem 1" action SetVariable("jogador_skin", 1)
        textbutton "Personagem 2" action SetVariable("jogador_skin", 2)
        textbutton "Personagem 3" action SetVariable("jogador_skin", 3)
        textbutton "Personagem 4" action SetVariable("jogador_skin", 4)

    # Botão Continuar destacado
    if jogador_skin != 0:
        frame:
            align (0.5, 0.8)
            background "#228B22"
            padding (15, 8)
            textbutton "CONTINUAR" action Return("continuar"):
                text_color "#FFFFFF"
                text_size 24
                text_bold True

    key "K_RETURN" action If(jogador_skin != 0, Return("continuar"))
           
label mundo0:
    # Iniciar o cronômetro quando o jogo efetivamente começar
    python:
        if persistent.start_time is None:
            persistent.start_time = time.time()
    
    scene city1
    show Guia neutral at right
    Guia "Em um futuro não muito distante, a humanidade alcançou incríveis avanços científicos!"

    show Guia sad at right
    Guia "Mas com isso também vieram desafios ainda maiores: o excesso de informação, a superficialidade do aprendizado e a desconexão entre teoria e prática."
    Guia "Para resolver esse problema, foi criado o Baú do Conhecimento, um artefato mágico-tecnológico capaz de conceder sabedoria profunda àqueles que provarem seu valor…"

    scene bau1
    show Guia neutral at right
    Guia "Mas ele está trancado por poderosos cristais desde que seu guardião desapareceu...."
    Guia "Esses cristais estão espalhados por diferentes mundos interdimensionais."

    scene saladosportais

    if jogador_skin == 1:
        show Skin1 neutral at left, escurecer
    elif jogador_skin == 2:
        show Skin2 neutral at left, escurecer
    elif jogador_skin == 3:
        show Skin3 neutral at left, escurecer
    elif jogador_skin == 4:
        show Skin4 neutral at left, escurecer

    show Guia neutral at right, normal

    Guia "Você, [jogador_nome], foi escolhido para ser o guardião do Baú do Conhecimento!" 
    Guia "Mas para isso, é necessário recuperar os cristais que prendem a tranca do Baú!"

    # Destacar jogador
    if jogador_skin == 1:
        show Skin1 confused at left, normal
    elif jogador_skin == 2:
        show Skin2 confused at left, normal
    elif jogador_skin == 3:
        show Skin3 confused at left, normal
    elif jogador_skin == 4:
        show Skin4 confused at left, normal

    show Guia neutral at right, escurecer
    p "?????"

    # Destacar Guia
    hide Guia neutral 
    show Guia happy at right, normal

    if jogador_skin == 1:
        show Skin1 confused at left,escurecer
    elif jogador_skin == 2:
        show Skin2 confused at left, escurecer
    elif jogador_skin == 3:
        show Skin3 confused at left, escurecer
    elif jogador_skin == 4:
        show Skin4 confused at left, escurecer

    Guia "Não se preocupe..."
    Guia "Porque eu, o seu misterioso e bem-humorado Guia, irei lhe acompanhar por toda a jornada!"

    # Destacar jogador
    if jogador_skin == 1:
        show Skin1 confused at left, normal
    elif jogador_skin == 2:
        show Skin2 confused at left, normal
    elif jogador_skin == 3:
        show Skin3 confused at left, normal
    elif jogador_skin == 4:
        show Skin4 confused at left, normal
 
 
    show Guia happy at right, escurecer
    p "...."
     
    scene portal
    show text "{size=40}{color=#F8F8F8}Vocês entram no primeiro portal...{/color}{/size}" at bottom_center_fade
    pause 2.5
    hide text

#MUNDO 1

    jump mundo1

label mundo1:
    scene black with fade
    show text "{size=60}{color=#FFFFFF}O PRIMEIRO CRISTAL:{/color}\n{size=45}{color=#CCCCCC}O Portal da verdade{/color}" with dissolve
    pause 3.0
    hide text with fade

    scene labirinto

    if jogador_skin == 1:
        show Skin1 neutral at left, escurecer
    elif jogador_skin == 2:
        show Skin2 neutral at left, escurecer
    elif jogador_skin == 3:
        show Skin3 neutral at left, escurecer
    elif jogador_skin == 4:
        show Skin4 neutral at left, escurecer

    show Guia neutral at right, normal

    Guia "Este é o caminho do portal da Verdade. Para avançar, você precisa responder afirmações de verdadeiro ou falso."
    Guia "Se você achar que a afirmação que o labirinto disse é {color=#00FF00}Verdadeira{/color} vire a {color=#00FF00}Direita!{/color}"
    Guia "Se achar que afirmação é {color=#FF0000}Falsa{/color} vá para {color=#FF0000}Esquerda{/color}!"
    
    p "Certo... {color=#00FF00}Verdade{/color} eu viro para {color=#00FF00}Direita{/color}, e {color=#FF0000}Falso{/color} para {color=#FF0000}Esquerda{/color}."
    Guia "Mas atenção! Virar para o lado {b}errado{/b} fará você cair no alçapão e {b}voltar ao início do labirinto{/b}!"

    if jogador_skin == 1:
        show Skin1 sad at left
    elif jogador_skin == 2:
        show Skin2 sad at left
    elif jogador_skin == 3:
        show Skin3 sad at left
    elif jogador_skin == 4:
        show Skin4 sad at left

    p "ughh... então errar me faz voltar tudo!"

    if jogador_skin == 1:
        show Skin1 neutral at left
    elif jogador_skin == 2:
        show Skin2 neutral at left
    elif jogador_skin == 3:
        show Skin3 neutral at left
    elif jogador_skin == 4:
        show Skin4 neutral at left

    p "Ugh, tudo bem..."

    if jogador_skin == 1:
        hide Skin1 neutral
        show Skin1 happy at left
    elif jogador_skin == 2:
        hide Skin2 neutral
        show Skin2 happy at left
    elif jogador_skin == 3:
        hide Skin3 neutral
        show Skin3 happy at left
    elif jogador_skin == 4:
        hide Skin4 neutral
        show Skin4 happy at left

    p "Então acho que é hora de testar meus conhecimentos!"
    hide Guia neutral
    show Guia happy at right
    Guia "Isso ae! Vamos lá!"

    jump perguntas_labirinto

# Sistema de erros no labirinto
label perguntas_labirinto:
    # Iniciar timer e contador apenas uma vez no início do labirinto
    if not labirinto_timer_iniciado:
        $ minigame_active = True
        $ minigame_start_time = time.time()
        $ labirinto_timer_iniciado = True
        $ tentativas_labirinto = 0  # Inicializar contador apenas uma vez
        $ pode_errar = True  # Resetar permissão de erro
        show screen minigame_timer
    
    call pergunta1 from _call_pergunta1
    call pergunta2 from _call_pergunta2
    call pergunta3 from _call_pergunta3
    call pergunta4 from _call_pergunta4
    call pergunta5 from _call_pergunta5
    jump fim_labirinto

label pergunta1:
    window hide
    scene labirinto_0
    menu:
        labirinto "A DSR propõe um processo com seis atividades principais." 
        "Verdadeiro":  # CORRETO
            jump labirinto_1
        "Falso":  # ERRADO
            if pode_errar:
                jump erro_labirinto
            else:
                scene trap
                pause 0.5
                "Você errou, mas pode tentar novamente..."
                pause 1.0
                jump pergunta1

label pergunta2:
    scene labirinto_1
    menu:
        labirinto "A modelagem dos sistemas de trabalho é realizada apenas no início do ciclo de melhoria."
        "Verdadeiro":  # CORRETO
            jump labirinto_2
        "Falso":  # ERRADO
            if pode_errar:
                jump erro_labirinto
            else:
                scene trap
                pause 0.5
                "Você errou, mas pode tentar novamente..."
                pause 1.0
                jump pergunta2

label pergunta3:
    scene labirinto_2
    menu:
        labirinto "A identificação de oportunidades de melhoria é feita por meio da análise dos sistemas de trabalho."
        "Verdadeiro":  # ERRADO
            if pode_errar:
                jump erro_labirinto
            else:
                scene trap
                pause 0.5
                "Você errou, mas pode tentar novamente..."
                pause 1.0
                jump pergunta3
        "Falso":  # CORRETO
            jump labirinto_3

label pergunta4:
    scene labirinto_3
    menu:
        labirinto "A implementação das mudanças não interfere nos sistemas existentes."
        "Verdadeiro":  # CORRETO
            jump labirinto_4
        "Falso":  # ERRADO
            if pode_errar:
                jump erro_labirinto
            else:
                scene trap
                pause 0.5
                "Você errou, mas pode tentar novamente..."
                pause 1.0
                jump pergunta4

label pergunta5:
    scene labirinto_4
    menu:
        labirinto "A avaliação dos resultados é fundamental para garantir a eficácia da melhoria."
        "Verdadeiro":  # CORRETO
            jump labirinto_5
        "Falso":  # ERRADO
            if pode_errar:
                jump erro_labirinto
            else:
                scene trap
                pause 0.5
                "Você errou, mas pode tentar novamente..."
                pause 1.0
                jump pergunta5

label erro_labirinto:
    $ tentativas_labirinto += 1

    if tentativas_labirinto >= 5:
        scene trap
        pause 0.5
        "Você errou novamente! Mas já errou muitas vezes..."
        "O labirinto teve pena de você e permitirá continuar daqui, mas sem pontuação!"
        return  # Retorna para continuar na próxima pergunta
    else:
        scene trap
        pause 0.5
        "Você errou! Um alçapão abriu no chão e você caiu no portal!"
        "Tentativas restantes: [5 - tentativas_labirinto]"
        scene portal with fade
        pause 1.5
        # O timer continua rodando - volta ao início do labirinto
        jump perguntas_labirinto


label labirinto_1:
    scene labirinto_1 with dissolve
    labirinto "Boa escolha."
    pause 1.5
    return

label labirinto_2:
    scene labirinto_2 with dissolve
    labirinto "Correto!"
    pause 1.5
    return

label labirinto_3:
    scene labirinto_3 with dissolve
    labirinto "Muito bem..."
    pause 1.5
    return

label labirinto_4:
    labirinto "Correto, impressionante!"
    scene labirinto_4 with dissolve
    pause 1.5
    return

label labirinto_5:
    labirinto "Parabens, o portal da verdade lhe espera..."
    scene labirinto_5 with dissolve
    pause 1.5
    jump fim_labirinto

label fim_labirinto:
    # Parar o timer e calcular pontuação
    $ minigame_active = False
    $ labirinto_timer_iniciado = False  # Reset para próxima vez
    hide screen minigame_timer
    
    # Calcular pontuação do labirinto
    python:
        if minigame_start_time is not None:
            tempo_gasto = time.time() - minigame_start_time
            # Se errou 5 ou mais vezes, não ganha pontos
            if tentativas_labirinto >= 5:
                pontos_labirinto = 0
                resultado_texto = "Você completou o labirinto, mas não ganhou pontos devido aos muitos erros."
            else:
                pontos_labirinto = max(0, 240 - int(tempo_gasto) - (tentativas_labirinto * 20))
                resultado_texto = f"Você ganhou {pontos_labirinto} pontos no labirinto!"
            pontuacao_total += pontos_labirinto
        else:
            pontos_labirinto = 0
            tempo_gasto = 0
            resultado_texto = "Erro no cálculo de pontuação."
    
    "[resultado_texto]"
    "Tempo gasto: [tempo_gasto:.1f] segundos"
    "Tentativas utilizadas: [tentativas_labirinto]/5"
    jump mundo2  # Continua para o próximo mundo

label fim_labirinto_sem_pontos:
    # Parar o timer sem dar pontos
    $ minigame_active = False
    $ labirinto_timer_iniciado = False  # Reset para próxima vez
    hide screen minigame_timer
    
    python:
        if minigame_start_time is not None:
            tempo_gasto = time.time() - minigame_start_time
        else:
            tempo_gasto = 0
            
    "Você completou o labirinto, mas não ganhou pontos devido às dificuldades."
    "Tempo gasto: [tempo_gasto:.1f] segundos"
    jump mundo2  # Continua para o próximo mundo


label mundo2:
    scene fimjogo 
    "Você vira a direita e o chão a sua frente se abre.É possível ver um cristal vermelho sintilando..."
    "Um portal se abre a sua frente"
        
    show Guia happy at right

    Guia "Você conseguiu! Encontrou o portal verdadeiro! E veja só... o primeiro cristal!"
    hide Guia happy 

    # Tela de transporte mais longa
    scene portal with fade
    show text "{size=40}{color=#F8F8F8}Transportando para o próximo mundo...{/color}{/size}" at bottom_center_fade
    pause 3.0
    hide text
    
    # play sound "transport.ogg" # Descomente se tiver o arquivo de som

    scene black with fade
    show text "{size=60}{color=#FFFFFF}O SEGUNDO CRISTAL:{/color}\n{size=45}{color=#CCCCCC}O Laboratório dos Genomas Perdidos{/color}" with dissolve
    pause 3.0
    hide text with fade
    
    scene lab1
    show Guia neutral at right
    Guia "Wow… parece que o segundo cristal está nesse… laboratório?"

    show cientista2 susto at center
    show Guia neutral at right, escurecer

    cientista1 "Aaaaaaah… não não não! Não é essa sequência!"
    hide cientista2 susto
    show cientista2 neutral at center, normal
    cientista2 "ah... nesse ritmo vou demorar meses para descobrir a sequência do genoma..."

    
    if jogador_skin == 1:
        show Skin1 neutral at left
    elif jogador_skin == 2:
        show Skin2 neutral at left
    elif jogador_skin == 3:
        show Skin3 neutral at left
    elif jogador_skin == 4:
        show Skin4 neutral at left

    show cientista2 neutral at center, escurecer

    p "…."
    Guia "O que tá rolando?"

    if jogador_skin == 1:
        show Skin1 neutral at left, escurecer
    elif jogador_skin == 2:
        show Skin2 neutral at left, escurecer
    elif jogador_skin == 3:
        show Skin3 neutral at left, escurecer
    elif jogador_skin == 4:
        show Skin4 neutral at left, escurecer

    show Guia neutral at right, escurecer

    show cientista2 neutral at center, normal
    cientista2 "Estamos quase conseguindo restaurar a sequência genética completa de um dinossauro…"
    hide cientista2 neutral
    show cientista2 susto at center, normal

    cientista2 "Hãn?! Q-Quem… são vocês?"

    show cientista2 susto at center, escurecer

    hide Guia neutral
    show Guia happy at right, normal

    Guia "Novos amigos?!"
    show Guia happy at right, escurecer 

    if jogador_skin == 1:
        hide Skin1 neutral
        show Skin1 confused at left, normal
    elif jogador_skin == 2:
        hide Skin2 neutral
        show Skin2 confused at left, normal
    elif jogador_skin == 3:
        hide Skin3 neutral
        show Skin3 confused at left, normal
    elif jogador_skin == 4:
        hide Skin4 neutral
        show Skin4 confused at left, normal

    p "... Então tá... Está tudo bem?"

    hide cientista2 susto 
    show cientista2 neutral at center, normal 

    if jogador_skin == 1:
        show Skin1 confused at left, escurecer
    elif jogador_skin == 2:
        show Skin2 confused at left, escurecer
    elif jogador_skin == 3:
        show Skin3 confused at left, escurecer
    elif jogador_skin == 4:
        show Skin4 confused at left, escurecer

    show cientista2 neutral at center, normal
    cientista2 "Estamos tãããooo perto de criar um dinossauro!! Mas tivemos um problema com a base de dados..."
    cientista2 "Infelizmente os fragmentos de DNA se embaralharam todos!"

    hide cientista2 neutral
    show cientista2 angry at center

    cientista2 "Eu sei que isso é coisa do Dr. Sparks…"
    cientista2 "Sem dúvida mexeu nos bancos de dados sem checar a veracidade das informações de novo!!!"

    hide Guia happy
    show cientista2 angry at center, escurecer

    show Guia neutral at right, normal
    Guia "Então, para criar um dinossauro, tudo que precisamos é organizar essas… informações…. na sequência lógica correta?"

    hide cientista2 angry

    show cientista2 neutral at center, normal
    show Guia neutral at right, escurecer 

    cientista2 "SIM!"

    show cientista2 neutral at center, normal
    show Guia neutral at right, escurecer 

    Guia "Hmm… essa é, sem dúvida alguma, uma missão para nosso futuro guardião do baú do conhecimento!"


    p "!!????"

    cientista2 "Finalmente você encontrou um novo guardião!!!"
    
    p "Mas…"
    cientista2 "Por favor, você precisa pelo menos tentar!"

    Guia "É isso aí… bora?"

    if jogador_skin == 1:
        hide Skin1 confused
        show Skin1 neutral at left
    elif jogador_skin == 2:
        hide Skin2 confused
        show Skin2 neutral at left
    elif jogador_skin == 3:
        hide Skin3 confused
        show Skin3 neutral at left
    elif jogador_skin == 4:
        hide Skin4 confused
        show Skin4 neutral at left

    p "...Okay… o que custa tentar."
    p "Mas me explique um pouco sobre essas… informações."

    cientista2 "Você precisa descobrir como os elementos se combinam melhor."
    cientista2 "Basta você ler a informação em cada elemento e definir com quais outros elementos eles fazem a combinação perfeita!"

    cientista2 "É... tipo... Imagina que em um elemento a informação é Maçã, você saberá que o elemento em que ela se liga é 'fruta', e que o elemento 'carro' se conecta com 'veículo', por exemplo."

    p "Entendi. Então eu tenho que identificar a ordem mais coerente entre os blocos apresentados."

    cientista2 "Isso! Você verá várias sequências de blocos possíveis. Analise com cuidado e selecione a única que faz sentido na ordem correta!"

    $ minigame_active = True
    $ minigame_start_time = time.time()
    show screen minigame_timer
    call jogo_laboratorio from _call_jogo_laboratorio
    $ minigame_active = False
    hide screen minigame_timer

        # Calcular pontuação do laboratório
    python:
        if minigame_start_time is not None:
            tempo_gasto_lab = time.time() - minigame_start_time
            pontos_laboratorio = max(0, 100 - int(tempo_gasto_lab))
            pontuacao_total += pontos_laboratorio
        else:
            pontos_laboratorio = 0
    
    "Você ganhou [pontos_laboratorio] pontos no laboratório!"
    "Tempo gasto: [tempo_gasto_lab:.1f] segundos"

    # Calcular pontuação do laboratório
    python:
        tempo_gasto_lab = time.time() - tempo_inicio_desafio
        pontos_laboratorio = max(0, 100 - int(tempo_gasto_lab))
        pontuacao_total += pontos_laboratorio
    
    "Você ganhou [pontos_laboratorio] pontos no laboratório!"

    hide cientista2 neutral 
    scene labdino

    show cientista2 neutral at right 
    cientista1 "Você… conseguiu!! Funcionou! A estrutura genética foi restaurada com perfeição!"
    hide cientista2 neutral

    scene lab1 with dissolve
    show dino at center
    show Guia happy at right 

    if jogador_skin == 1:
        show Skin1 happy at left
    elif jogador_skin == 2:
        show Skin2 happy at left
    elif jogador_skin == 3:
        show Skin3 happy at left
    elif jogador_skin == 4:
        show Skin4 happy at left

    dino "Rawwwwn!"
    p "Que fofura!!!"
    Guia "Talvez seja a coisa mais legal que eu já vi na vida!"
    hide Guia happy 
    hide dino 

    scene dinocristal with dissolve
    show cientista2 neutral at right
    cientista2 "Ei… isso aqui apareceu junto com ele… é um cristal?"
    
    scene lab1
    show dinocristal at center
    hide cientista2 neutral
    show Guia happy at right 
    Guia "Você conseguiu mais um cristal!"

    scene portal
    show text "{size=40}{color=#F8F8F8}O cristal brilha e um portal se abre… vocês caem dentro do portal.{/color}{/size}" at bottom_center_fade
    pause 2.5
    hide text

    jump mundo3

#MUNDO 3

label mundo3:

    scene black with fade
    show text "{size=60}{color=#FFFFFF}OS ÚLTIMOS CRISTAIS:{/color}\n{size=45}{color=#CCCCCC}O cientista maluco{/color}" with dissolve
    pause 3.0
    hide text with fade

    scene lab2R

    if jogador_skin == 1:
        show Skin1 confused at left
    elif jogador_skin == 2:
        show Skin2 confused at left
    elif jogador_skin == 3:
        show Skin3 confused at left
    elif jogador_skin == 4:
        show Skin4 confused at left

    show Guia neutral at right


    p "Whoa… essa foi inesperada. Onde estamos?"
    Guia "Ah… não acredito…"
    p "??"
    Guia "É o castelo do Dr. Ignátius Sparks. Nunca sai coisa boa daqui."

    p "… o Dr. Sparks seria aquele cara choramingando ali?"

    show sparks sad at center

    sparks "De novo não…. por quê?"

    # NO FUTORO add play sound alarm

    Guia "Hey Dr. Sparks, o que está acontecendo?"

    sparks "Ah, meu caro… Eu estava tão empolgado com minha mais nova invenção que não conferi se cada etapa estava correta!"
    sparks "As primeiras informações que eu achei pareciam tão… verdadeiras. Eu acabei não checando a veracidade…"

    p "... E o que isso tem a ver com esse alarme horroroso?"

    sparks "É que… eu meio que ativei o modo de autodestruição do laboratório."

    hide Guia neutral
    show Guia sad at right 

    if jogador_skin == 1:
        hide Skin1 confused
        show Skin1 sad at left
    elif jogador_skin == 2:
        hide Skin2 confused
        show Skin2 sad at left
    elif jogador_skin == 3:
        hide Skin3 confused
        show Skin3 sad at left
    elif jogador_skin == 4:
        hide Skin4 confused
        show Skin4 sad at left


    p "!!!!!!!!!!!!!"
    Guia "Então DESATIVE!"

    sparks "Sim, sim… eu só preciso achar a senha. Eu anotei por aqui… em um artigo de Peffers, et al., tenho certeza disso."

    sparks "Não, não, não!!!"
    Guia "????"

    

    scene paginas_rasgadas

    sparks "Houve uma pequena… explosão enquanto testava minha invenção e… a página com o código foi rasgada em vários pedaços."
    p "Você só pode estar brincando comigo!"
    Guia "Vem logo, me ajude a montar esses pedaços pra descobrir o código!!!"
    p "Ugh… tá bom!"

    

    $ minigame_active = True
    $ minigame_start_time = time.time()
    show screen minigame_timer
    call jogo_castelo from _call_jogo_castelo
    $ minigame_active = False
    hide screen minigame_timer

    # calcular pontuação para o
    python:
        if minigame_start_time is not None:
            tempo_gasto_castelo = time.time() - minigame_start_time
            pontos_castelo = max(0, 120 - int(tempo_gasto_castelo))
            pontuacao_total += pontos_castelo
        else:
            pontos_castelo = 0
    
    "Você ganhou [pontos_castelo] pontos no castelo!"
    "Tempo gasto: [tempo_gasto_castelo:.1f] segundos"
    

    scene lab2V with fade

    show Guia happy at center
    show sparks happy at right

    if jogador_skin == 1:
        show Skin1 neutral at left
    elif jogador_skin == 2:
        show Skin2 neutral at left
    elif jogador_skin == 3:
        show Skin3 neutral at left
    elif jogador_skin == 4:
        show Skin4 neutral at left

    
    Guia "Ufa! Essa foi por pouco..."
    
    sparks "Muito obrigada! Aqui... como agradescimento"

   
    hide Guia happy 
    hide sparks happy 

    if jogador_skin == 1:
        show Skin1 neutral at left
        hide Skin1 neutral
    elif jogador_skin == 2:
        show Skin2 neutral at left
        hide Skin2 neutral
    elif jogador_skin == 3:
        show Skin3 neutral at left
        hide Skin3 neutral
    elif jogador_skin == 4:
        show Skin4 neutral at left
        hide Skin4 neutral

    scene labcristal
    show text "{size=40}{color=#F8F8F8}Dr. Sparks lhe dá dois cristais!{/color}{/size}" at bottom_center_fade
    pause 2.5
    hide text

    scene lab2V

    show Guia happy at center
    show sparks happy at right

    if jogador_skin == 1:
        show Skin1 happy at left
    elif jogador_skin == 2:
        show Skin2 happy at left
    elif jogador_skin == 3:
        show Skin3 happy at left
    elif jogador_skin == 4:
        show Skin4 happy at left

    p "wow... esses são os últimos critais?!"

    Guia "Até que valeu a pena todo essa drenalina!"

    scene portal
    
    # Tela de transporte mais longa
    scene black with fade
    show text "{size=40}{color=#F8F8F8}Transportando para o próximo mundo...{/color}{/size}" at bottom_center_fade
    pause 3.0
    hide text
    
    # play sound "transport.ogg" # Descomente se tiver o arquivo de som

    show text "{size=40}{color=#F8F8F8}Com o brilho dos quatro cristais o portal se abre!{/color}{/size}" at bottom_center_fade
    pause 2.5
    hide text

label mundo4:
    scene black with fade
    show text "{size=60}{color=#FFFFFF}O Baú do Conhecimento:{/color}\n{size=45}{color=#CCCCCC}O novo guardião{/color}" with dissolve
    pause 3.0
    hide text with fade

    scene bau1 

    if jogador_skin == 1:
        show Skin1 neutral at left
    elif jogador_skin == 2:
        show Skin2 neutral at left
    elif jogador_skin == 3:
        show Skin3 neutral at left
    elif jogador_skin == 4:
        show Skin4 neutral at left
    
    show Guia happy at right 

    Guia "Finalmente! Essa é a sala do baú do conhecimento!"

    p "..."

    Guia "Por quê você está parado aí? Vamos lá, coloque os quatro cristais!"

    p "Okay..."

    scene bau2 with fade 
    "{size=40}{color=#F8F8F8}Você encaixa os cristais no baú...{/color}{/size}" 
  
    scene bau3 with fade 
    "{size=40}{color=#F8F8F8}O Baú começa a brilhar e se abrir!{/color}{/size}"

    "{size=40}{color=#F8F8F8}Você nota... algo... saindo dele.{/color}{/size}" 
    
    scene bau2 
    show ghost at center 

    ghost "Bravo, aprendiz. Você reuniu os cristais e rompeu minhas trancas."
    ghost "Mas saiba... o verdadeiro conhecimento não é algo que se guarda apenas para si! Você só poderá ser meu legítimo guardião quando for capaz de {b}ensinar{/b} o que aprendeu!"
    
    if jogador_skin == 1:
        hide Skin1 neutral
        show Skin1 confused at left
    elif jogador_skin == 2:
        hide Skin2 neutral at left
        show Skin2 confused at left
    elif jogador_skin == 3:
        hide Skin3 neutral at left
        show Skin3 confused at left
    elif jogador_skin == 4:
        hide Skin4 neutral at left
        show Skin4 confused at left
    
    hide Guia happy

    p "Ensinar?"
    ghost "Sim, ensinar. Aquele que guarda sem partilhar não é guardião, é carcereiro. Ensine e o Baú do Conhecimento será teu" 
    p "Mas como?"
    ghost "Reúna, em uma apresentação, tudo o que você aprendeu nos quatro mundos e explique a metodologia DSR."
    ghost "Confie em si mesmo, escolha o formato que preferir... slides, documento Word ou PDF, e envie seu arquivo pelo link abaixo"
  

label abrir_drive:
    scene end1
    
    # Mostrar pontuação final
    "Parabéns! Você completou a jornada!"
    "Pontuação total: [pontuacao_total] pontos"
    
    menu:
        "📂 Clique aqui para enviar seu arquivo":
            python:
                renpy.open_url("https://drive.google.com/drive/folders/1gksfAzld6-jBaW8N5hrk0iuZB4NfswTR?usp=drive_link")

# Tela final de conclusão
label final_conclusao:
    scene black with fade
    show text "{size=60}{color=#FFFFFF}PARABÉNS!{/color}\n{size=45}{color=#CCCCCC}Você se tornou o novo Guardião do Baú do Conhecimento!{/color}\n\n{size=30}Pontuação Final: [pontuacao_total] pontos{/color}" with dissolve
    pause 5.0
    
    scene end1
    show text "{size=40}{color=#F8F8F8}Obrigado por jogar!{/color}{/size}" at bottom_center_fade
    pause 3.0
    
    return

#JOGOS ESTÃO AQUI: 


# JOGO DO LABORATÓRIO COM PONTUAÇÃO
screen jogo_laboratorio_mapa():
    tag menu
    add "tela_jogo_laboratorio.png"

    # Opção A
    imagebutton:
        xpos 45
        ypos 330
        xsize 570
        ysize 160
        idle Solid((0, 0, 0, 0))  # invisível
        hover Solid((255, 255, 255, 64))  # branco semi-transparente ao passar o mouse
        action Jump("resposta_a")

    # Opção B
    imagebutton:
        xpos 690
        ypos 330
        xsize 570
        ysize 160
        idle Solid((0, 0, 0, 0))
        hover Solid((255, 255, 255, 64))
        action Jump("resposta_b")

    # Opção C
    imagebutton:
        xpos 45
        ypos 535
        xsize 570
        ysize 160
        idle Solid((0, 0, 0, 0))
        hover Solid((255, 255, 255, 64))
        action Jump("resposta_c")

    # Opção D
    imagebutton:
        xpos 690
        ypos 535
        xsize 570
        ysize 160
        idle Solid((0, 0, 0, 0))
        hover Solid((255, 255, 255, 64))
        action Jump("resposta_d")

label jogo_laboratorio:
    # IMPORTANTE: Só inicia o timer se ainda não foi iniciado
    if not minigame_active:
        $ minigame_active = True
        $ minigame_start_time = time.time()
        $ tentativas_laboratorio = 0
        show screen minigame_timer
    
    call screen jogo_laboratorio_mapa
    return

label resposta_a:
    $ tentativas_laboratorio += 1
    "Hmm... quase lá."
    jump jogo_laboratorio

label resposta_b:
    $ tentativas_laboratorio += 1
    "Não está na ordem correta."
    jump jogo_laboratorio

label resposta_c:
    "Muito bem! Essa é a sequência correta!"
    
    # Parar o timer e calcular pontuação
    $ minigame_active = False
    hide screen minigame_timer
    
    python:
        if minigame_start_time is not None:
            tempo_gasto_lab = time.time() - minigame_start_time
            # Pontuação baseada no tempo e tentativas
            pontos_base = 100
            penalidade_tempo = int(tempo_gasto_lab // 10)  # -1 ponto a cada 10 segundos
            penalidade_tentativas = tentativas_laboratorio * 5  # -5 pontos por tentativa errada
            pontos_laboratorio = max(0, pontos_base - penalidade_tempo - penalidade_tentativas)
            pontuacao_total += pontos_laboratorio
        else:
            pontos_laboratorio = 0
            tempo_gasto_lab = 0
    
    "Você ganhou [pontos_laboratorio] pontos no laboratório!"
    "Tempo gasto: [tempo_gasto_lab:.1f] segundos"
    "Tentativas erradas: [tentativas_laboratorio]"
    return

label resposta_d:
    $ tentativas_laboratorio += 1
    "Não é isso."
    jump jogo_laboratorio

# JOGO DO CASTELO COM PONTUAÇÃO

label jogo_castelo:
    # Iniciar o timer do minijogo
    $ minigame_active = True
    $ minigame_start_time = time.time()
    $ tentativas_castelo = 0
    show screen minigame_timer
    
    scene tela_jogo_castelo
    show Guia neutral at right 
    Guia "Você precisa ordenar cada bloco numerado. Os números na sequência formam a senha para desativar o auto‑destruidor!"
    hide Guia neutral

    jump pergunta_senha_castelo

label pergunta_senha_castelo:
    "Leia os blocos abaixo e escolha a sequência correta da metodologia DSR de Peffers et al."
    
    $ resposta = renpy.input("Digite a senha correta formada pelos blocos (Ex: 123456):")
    $ tentativas_castelo += 1
    
    if resposta == "262454":
        "Senha correta! O sistema de autodestruição foi desativado."
        
        # Parar o timer e calcular pontuação
        $ minigame_active = False
        hide screen minigame_timer
        
        python:
            if minigame_start_time is not None:
                tempo_gasto_castelo = time.time() - minigame_start_time
                # Pontuação baseada no tempo e tentativas
                pontos_base = 120
                penalidade_tempo = int(tempo_gasto_castelo // 15)  # -1 ponto a cada 15 segundos
                penalidade_tentativas = (tentativas_castelo - 1) * 10  # -10 pontos por tentativa errada (primeira tentativa não conta)
                pontos_castelo = max(0, pontos_base - penalidade_tempo - penalidade_tentativas)
                pontuacao_total += pontos_castelo
            else:
                pontos_castelo = 0
                tempo_gasto_castelo = 0
        
        "Você ganhou [pontos_castelo] pontos no castelo!"
        "Tempo gasto: [tempo_gasto_castelo:.1f] segundos"
        "Tentativas utilizadas: [tentativas_castelo]"
        return
    else:
        "Não é essa a senha... vamos tentar novamente."
        jump pergunta_senha_castelo
        