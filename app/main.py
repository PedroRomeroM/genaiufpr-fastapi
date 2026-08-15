"""API de piadas leves e adequadas para todas as idades."""

from random import choice

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel


class Joke(BaseModel):
    """Uma piada curta, sem conteúdo ofensivo."""

    id: int
    category: str
    question: str
    answer: str


# Piadas geradas por IA.
JOKES: tuple[Joke, ...] = (
    Joke(
        id=1,
        category="programação",
        question="Por que o computador foi ao médico?",
        answer="Porque ele estava com um vírus.",
    ),
    Joke(
        id=2,
        category="programação",
        question="Por que o programador levou uma lanterna para o trabalho?",
        answer="Para encontrar os bugs escondidos.",
    ),
    Joke(
        id=3,
        category="programação",
        question="O que o teclado disse para o programador?",
        answer="Pode contar comigo em cada tecla.",
    ),
    Joke(
        id=4,
        category="programação",
        question="Por que o desenvolvedor usa óculos?",
        answer="Porque não consegue C#.",
    ),
    Joke(
        id=5,
        category="programação",
        question="Por que a variável foi ao psicólogo?",
        answer="Porque ela tinha muitos valores para resolver.",
    ),
    Joke(
        id=6,
        category="programação",
        question="O que uma função disse para a outra?",
        answer="Você me completa.",
    ),
    Joke(
        id=7,
        category="programação",
        question="Por que o programador levou uma escada para o trabalho?",
        answer="Porque queria subir de nível.",
    ),
    Joke(
        id=8,
        category="programação",
        question="Qual é a sobremesa favorita do programador?",
        answer="Cookie.",
    ),
    Joke(
        id=9,
        category="programação",
        question="Por que o código foi ao dentista?",
        answer="Para tratar uma cárie de cache.",
    ),
    Joke(
        id=10,
        category="programação",
        question="O que o computador fez no fim de semana?",
        answer="Descansou em modo de suspensão.",
    ),
    Joke(
        id=11,
        category="animais",
        question="Qual é o animal mais antigo do mundo?",
        answer="A zebra, porque ela é em preto e branco.",
    ),
    Joke(
        id=12,
        category="animais",
        question="Qual peixe cai do céu?",
        answer="O atum, porque ele vem em lata.",
    ),
    Joke(
        id=13,
        category="animais",
        question="Por que a girafa não usa elevador?",
        answer="Porque ela já alcança os andares mais altos.",
    ),
    Joke(
        id=14,
        category="animais",
        question="Qual animal gosta de usar o computador?",
        answer="O rato.",
    ),
    Joke(
        id=15,
        category="animais",
        question="O que a minhoca falou para a outra?",
        answer="Vou dar uma volta na maçã.",
    ),
    Joke(
        id=16,
        category="animais",
        question="Por que o cachorro sentou na sombra?",
        answer="Porque estava cansado de correr atrás do próprio rabo.",
    ),
    Joke(
        id=17,
        category="animais",
        question="Qual é o animal mais pontual?",
        answer="O galo, porque sempre acorda cedo.",
    ),
    Joke(
        id=18,
        category="animais",
        question="Por que o peixe não usa computador?",
        answer="Porque tem medo da rede.",
    ),
    Joke(
        id=19,
        category="animais",
        question="O que o leão disse para o filhote antes da escola?",
        answer="Vá com coragem e faça bonito.",
    ),
    Joke(
        id=20,
        category="animais",
        question="Qual animal vive dizendo que está bem?",
        answer="O panda, porque está sempre em paz.",
    ),
    Joke(
        id=21,
        category="escola",
        question="Qual é o cúmulo da paciência?",
        answer="Esperar sentado numa sala de espera.",
    ),
    Joke(
        id=22,
        category="escola",
        question="Por que o livro de matemática ficou triste?",
        answer="Porque tinha muitos problemas.",
    ),
    Joke(
        id=23,
        category="escola",
        question="O que o lápis falou para o papel?",
        answer="Você é uma folha em branco de possibilidades.",
    ),
    Joke(
        id=24,
        category="escola",
        question="Por que a régua foi para a escola?",
        answer="Para aprender a medir as palavras.",
    ),
    Joke(
        id=25,
        category="escola",
        question="Qual matéria é a preferida do relógio?",
        answer="História, porque ele gosta de contar o tempo.",
    ),
    Joke(
        id=26,
        category="escola",
        question="Por que o caderno levou um guarda-chuva?",
        answer="Porque a aula tinha previsão de muitas anotações.",
    ),
    Joke(
        id=27,
        category="escola",
        question="O que a borracha disse para o erro?",
        answer="Não se preocupe, eu resolvo isso.",
    ),
    Joke(
        id=28,
        category="escola",
        question="Por que o dicionário é tão tranquilo?",
        answer="Porque ele sempre tem a palavra certa.",
    ),
    Joke(
        id=29,
        category="escola",
        question="Qual é o material escolar mais organizado?",
        answer="A agenda, porque ela não perde nenhum compromisso.",
    ),
    Joke(
        id=30,
        category="escola",
        question="Por que o professor levou um mapa para a aula?",
        answer="Para mostrar que aprender é uma grande viagem.",
    ),
    Joke(
        id=31,
        category="comida",
        question="O que o zero disse para o oito?",
        answer="Que cinto bonito!",
    ),
    Joke(
        id=32,
        category="comida",
        question="Por que o tomate ficou vermelho?",
        answer="Porque viu a salada se trocando.",
    ),
    Joke(
        id=33,
        category="comida",
        question="O que o pão falou para a manteiga?",
        answer="Você passa uma energia muito boa.",
    ),
    Joke(
        id=34,
        category="comida",
        question="Qual é o café mais animado?",
        answer="O expresso, porque está sempre acelerado.",
    ),
    Joke(
        id=35,
        category="comida",
        question="Por que a banana foi ao médico?",
        answer="Porque ela não estava se sentindo muito bem da casca.",
    ),
    Joke(
        id=36,
        category="comida",
        question="O que a pizza disse para o queijo?",
        answer="Você deixa tudo mais gostoso.",
    ),
    Joke(
        id=37,
        category="comida",
        question="Qual doce adora contar histórias?",
        answer="O bombom, porque sempre tem um recheio interessante.",
    ),
    Joke(
        id=38,
        category="comida",
        question="Por que o biscoito foi para a praia?",
        answer="Para pegar uma cor dourada.",
    ),
    Joke(
        id=39,
        category="comida",
        question="O que o sorvete disse no verão?",
        answer="Hoje eu vou derreter de alegria.",
    ),
    Joke(
        id=40,
        category="comida",
        question="Qual fruta gosta de música?",
        answer="A uva, porque ela adora um bom som.",
    ),
)

app = FastAPI(
    title="Piadas Leves API",
    description="Uma coleção pequena de piadas apropriadas para todas as idades.",
    version="1.0.0",
)


@app.get("/", tags=["status"])
def root() -> dict[str, str]:
    """Apresenta a API e indica onde encontrar a documentação interativa."""

    return {"message": "Bem-vindo à Piadas Leves API! Consulte /docs para usar os endpoints."}


@app.get("/health", tags=["status"])
def health_check() -> dict[str, str]:
    """Endpoint simples para verificar se a aplicação está disponível."""

    return {"status": "ok"}


@app.get("/jokes", response_model=list[Joke], tags=["piadas"])
def list_jokes(
    category: str | None = Query(
        default=None,
        description="Filtra as piadas por categoria, sem diferenciar maiúsculas de minúsculas.",
    ),
) -> tuple[Joke, ...]:
    """Lista as piadas, opcionalmente filtradas por categoria."""

    if category is None:
        return JOKES

    normalized_category = category.strip().casefold()
    return tuple(joke for joke in JOKES if joke.category.casefold() == normalized_category)


@app.get("/jokes/random", response_model=Joke, tags=["piadas"])
def random_joke(
    category: str | None = Query(
        default=None,
        description="Restringe o sorteio a uma categoria específica.",
    ),
) -> Joke:
    """Retorna uma piada aleatória, sempre leve."""

    filtered_jokes = list_jokes(category)
    if not filtered_jokes:
        raise HTTPException(status_code=404, detail="Nenhuma piada encontrada para essa categoria.")
    return choice(filtered_jokes)


@app.get("/jokes/{joke_id}", response_model=Joke, tags=["piadas"])
def get_joke(joke_id: int) -> Joke:
    """Busca uma piada pelo identificador."""

    for joke in JOKES:
        if joke.id == joke_id:
            return joke
    raise HTTPException(status_code=404, detail="Piada não encontrada.")
