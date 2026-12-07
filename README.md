# Atividade ReservaLab Dev 1

É um sistema de reserva de laboratórios, usando Python, Django, DRF (Django Rest Framework), node.js, Next.js, React e Tailwind css.


## Dentro do backend rode os comandos no terminal:

``` shell
#instalações e preparação do ambiente virtual
python -m venv .venv
# Windows:
.venv\Scripts\activate # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

# crie as tabelas, carregue os dados das fixtures e inicie o servidor
python manage.py migrate
python manage.py loaddata laboratorios
python manage.py runserver
```
## Dentro do frontend rode os comandos no terminal (de preferencia diferente do primeiro):

```shell
# instale as dependencias
npm install
# inicie o servidor
npm run dev
```

Um último aviso deixe ambos os servidores rodando, para que o frontend funcione da forma correta.