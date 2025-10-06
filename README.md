API REST desenvolvida em Python3 utilizando aprendizagem em sala de aula, documentações via Internet e comunidade Python via Discord.

---

## 👥 Integrantes
| Nome | RA |
|------|----|
| Matheus Borges Sampaio | 2500405 |
| Marcos Vinicius Souza Meira Camilo | 2401805 |
| Felipe Moura | 2503910 |

---

## ⚙️ Como rodar localmente

### 1️⃣ Criar e ativar o ambiente virtual

python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux

### 2️⃣ Instalar dependências

pip install -r requirements.txt

##  3️⃣ Executar a aplicação

python run.py

## 4️⃣ Acessar

Aplicação: http://127.0.0.1:5000

Documentação Swagger: http://127.0.0.1:5000/apidocs


🧩 Endpoints principais
Professores
Método	Endpoint	Descrição
GET	/professores/	Lista todos os professores
GET	/professores/<id>	Retorna professor pelo ID
POST	/professores/	Cria novo professor
PUT	/professores/<id>	Atualiza um professor
DELETE	/professores/<id>	Exclui um professor

Alunos
Método	Endpoint	Descrição
GET	/alunos/	Lista todos os alunos
GET	/alunos/<id>	Retorna aluno pelo ID
POST	/alunos/	Cria novo aluno
PUT	/alunos/<id>	Atualiza dados do aluno
DELETE	/alunos/<id>	Remove aluno

Turmas
Método	Endpoint	Descrição
GET	/turmas/	Lista todas as turmas
GET	/turmas/<id>	Retorna turma pelo ID
POST	/turmas/	Cria nova turma
PUT	/turmas/<id>	Atualiza turma existente
DELETE	/turmas/<id>	Exclui turma


🐳 Rodando com Docker

docker build -t flask-mvc-beginner .
docker run -p 5000:5000 flask-mvc-beginner

Acesse: http://localhost:5000/apidocs


--- Arquitetura do projeto --- 
app/
├── controllers/      # Blueprints (Professores, Alunos, Turmas)
├── models/           # Classes ORM (SQLAlchemy)
├── database.py       # Inicialização do banco (SQLAlchemy)
├── __init__.py       # Criação da app e registro dos blueprints
run.py                # Ponto de entrada da aplicação
requirements.txt      # Dependências do projeto