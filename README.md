# SentinelaLog Web
Os arquivos em original/ são os arquivos originais do ZIP, sem alterações. O Flask executa main.py e encaminha as entradas e saídas para a interface web. Não há reimplementação em JavaScript.

## Executar no computador anfitrião
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py

Abra http://localhost:8000. Clique em Nova sessão e siga as instruções do próprio programa. A primeira sessão solicita cadastro do administrador. Para IA real, configure GROQ_API_KEY no ambiente do servidor; nunca no JavaScript.

## Limitações
Interface de formulário e saída textual, não painel CRUD gráfico. Cada sessão tem arquivos TXT temporários isolados, descartados ao reiniciar ou expirar. A identificação de máquina original identifica o servidor, não o visitante. Horário é o do servidor. Não é autenticação de produção. Não exponha publicamente com dados reais ou chave de IA sem autenticação, limites de uso e revisão de segurança. GitHub Pages e Netlify Drop não executam este servidor Python. Para acesso remoto é necessário hospedar o backend em serviço compatível, com um único processo de aplicação para esta arquitetura em memória. O servidor Flask de desenvolvimento é apenas para testes locais.

## Segurança da demonstração
A versão revisada altera a camada web e os módulos de IA. Use um único worker Gunicorn (sem preload), como na configuração atual do Render. A cota SQLite temporária é compartilhada pelos subprocessos: 10 tentativas por sessão por hora, intervalo de 5 segundos e 100 tentativas por dia UTC. Reiniciar o servidor reinicia a cota; novas sessões podem contornar a cota individual, mas não a global enquanto o servidor estiver ativo. Não é uma proteção distribuída ou persistente. Sessões inativas expiram em 15 minutos, com limpeza periódica. Use apenas dados fictícios. Não é um sistema de produção. Configure limites também no provedor da API, quando disponíveis.

<div align="center">

<img src="static/favicon.svg" width="80" alt="SentinelaOnline">

# SentinelaOnline

**Do terminal à web.**

Uma aplicação web de monitoramento de acessos,
segurança e inteligência artificial.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/pt-BR/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/pt-BR/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript)
[![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)](https://groq.com/)
[![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)](https://render.com/)

[![Acessar aplicação](https://img.shields.io/badge/ACESSAR_APLICAÇÃO-6EE7B7?style=for-the-badge&logo=googlechrome&logoColor=black)](https://sentinelaonline.onrender.com/)

</div>

---

## Sobre o projeto

O **SentinelaOnline** é uma adaptação web do SentinelaLog,
projeto originalmente desenvolvido em equipe na disciplina
de Fundamentos de Programação do curso de Ciência da
Computação da CESAR School.

O sistema foi desenvolvido com o objetivo de monitorar
acessos a um laboratório de informática, gerenciar usuários,
controlar permissões, identificar comportamentos suspeitos
e auxiliar na análise de registros por meio de inteligência
artificial.

Nesta versão, a lógica original em Python foi integrada
a uma interface web, permitindo que o sistema seja
executado diretamente pelo navegador.

## Motivação

A ideia de desenvolver o SentinelaOnline surgiu da vontade
de tornar o projeto original mais palpável, acessível
e intuitivo.

Embora a execução de um programa pelo terminal seja
natural para quem possui familiaridade com programação,
essa experiência pode parecer abstrata para pessoas que
não fazem parte desse universo.

A necessidade de instalar Python, configurar dependências
e executar comandos acaba criando uma barreira entre
o código e sua aplicação prática.

Por isso, a proposta foi transformar o SentinelaLog
em uma experiência concreta e interativa, permitindo
que qualquer pessoa pudesse experimentar o sistema
sem precisar compreender sua implementação interna.

Além disso, o desenvolvimento da versão web possibilitou
explorar como Python, HTML, CSS e JavaScript podem
trabalhar em conjunto na construção de uma aplicação.

Mais do que disponibilizar um código na internet,
o objetivo foi aproximar as pessoas da aplicação
prática da computação.

## Demonstração

A aplicação está disponível publicamente em:

**https://sentinelaonline.onrender.com/**

Não é necessário instalar nenhum programa para utilizar
a versão online.

> [!NOTE]
> A aplicação está hospedada no plano gratuito do Render.
> O primeiro acesso após um período de inatividade pode
> demorar aproximadamente 50 segundos ou mais.

> [!IMPORTANT]
> Este projeto é uma demonstração acadêmica.
> Utilize apenas dados fictícios durante os testes.

## Funcionalidades

### Sistema original

- Cadastro e gerenciamento de usuários.
- Autenticação e controle de permissões.
- Verificação de horários de acesso.
- Registro de tentativas de acesso.
- Bloqueio e desbloqueio de máquinas.
- Geração de relatórios.
- Identificação de comportamentos suspeitos.
- Agente de inteligência artificial.
- Perguntas prontas e conversa aberta com a IA.

### Versão web

- Execução diretamente pelo navegador.
- Integração com o código original em Python.
- Terminal virtual interativo.
- Sessões independentes entre visitantes.
- Armazenamento temporário de registros.
- Limites de utilização da inteligência artificial.
- Encerramento de sessões por inatividade.
- Interface responsiva.
- Modo claro e escuro.
- Modo de tela cheia.
- Animações e transições suaves.
- Indicador visual de sessão ativa.
- Favicon personalizado.

## Design e experiência do usuário

A interface foi desenvolvida com uma abordagem minimalista,
inspirada em princípios de design presentes nos produtos
da Apple, como simplicidade, clareza, consistência
e atenção aos detalhes.

A identidade visual utiliza tons neutros e verde-menta,
remetendo à tecnologia, segurança e monitoramento.

O projeto busca equilibrar uma apresentação moderna
com a preservação da experiência original de interação
por meio do terminal.

Entre os princípios adotados estão:

- Hierarquia visual.
- Legibilidade e contraste.
- Consistência entre componentes.
- Espaçamento e organização.
- Redução de elementos decorativos desnecessários.
- Feedback visual.
- Adaptação a diferentes tamanhos de tela.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Lógica principal do sistema |
| Flask | Backend e comunicação com o navegador |
| HTML5 | Estrutura da interface web |
| CSS3 | Estilização, temas e responsividade |
| JavaScript | Interatividade e comunicação com o backend |
| Groq API | Integração com inteligência artificial |
| SQLite | Controle temporário de cotas da IA |
| Gunicorn | Servidor WSGI de produção |
| Render | Hospedagem e deploy automatizado |
| Git | Controle de versionamento |
| GitHub | Armazenamento e publicação do código |

## Arquitetura

O SentinelaOnline preserva a lógica central do projeto
original, utilizando Flask como camada intermediária
entre o navegador e o programa Python.

O JavaScript é responsável pela comunicação com o
servidor e pela interatividade da interface, sem
reescrever a lógica principal do SentinelaLog.

```mermaid
flowchart TD
    A["Usuário / Navegador"] <--> B["HTML, CSS e JavaScript"]
    B <--> C["Flask"]
    C <--> D["Processo Python"]
    D <--> E["Registros temporários"]
    D <--> F["Groq API"]

    style A stroke:#6EE7B7,stroke-width:2px
    style B stroke:#6EE7B7,stroke-width:2px
    style C stroke:#6EE7B7,stroke-width:2px
    style D stroke:#6EE7B7,stroke-width:2px
    style E stroke:#6EE7B7,stroke-width:2px
    style F stroke:#6EE7B7,stroke-width:2px
```

Cada sessão possui seu próprio processo e diretório
temporário, reduzindo o risco de compartilhamento
indevido de registros entre visitantes.

## Estrutura do projeto

```text
SentinelaOnline/
│
├── original/
│   └── Módulos do SentinelaLog em Python
│
├── static/
│   ├── favicon.svg
│   ├── interface.js
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## Executando localmente

### Pré-requisitos

- Python 3
- Git
- pip

### 1. Clone o repositório

```bash
git clone https://github.com/pmac0S/SentinelaOnline.git
cd SentinelaOnline
```

### 2. Crie um ambiente virtual

```bash
python3 -m venv .venv
```

### 3. Ative o ambiente virtual

macOS ou Linux:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure a inteligência artificial (opcional)

Para utilizar o agente de inteligência artificial,
obtenha uma chave da API da Groq e configure a variável
de ambiente `GROQ_API_KEY`.

macOS ou Linux:

```bash
export GROQ_API_KEY="sua_chave"
```

Windows (PowerShell):

```powershell
$env:GROQ_API_KEY="sua_chave"
```

Nunca publique sua chave no GitHub ou no código frontend.

### 6. Execute a aplicação

```bash
python app.py
```

Acesse:

```text
http://127.0.0.1:8000
```

Clique em **Nova sessão** e siga as instruções
apresentadas pelo sistema.

## Hospedagem

A aplicação está hospedada no Render, utilizando
Gunicorn como servidor WSGI.

O comando de inicialização utilizado é:

```bash
gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 4 app:app
```

O deploy automático está integrado ao GitHub,
permitindo a publicação de atualizações enviadas
à branch `main`.

A arquitetura atual utiliza um único worker,
pois o gerenciamento das sessões depende de
informações armazenadas na memória do processo.

Não utilize múltiplos workers ou preload sem
adaptar o gerenciamento de sessões.

## Segurança e privacidade

A publicação do sistema na internet exigiu a
implementação de mecanismos adicionais de proteção.

### Isolamento de sessões

Cada sessão possui arquivos TXT temporários e isolados,
descartados quando a sessão é reiniciada ou expira.

Sessões inativas expiram após 15 minutos, com
limpeza periódica dos recursos associados.

### Limites de utilização da IA

Para reduzir o consumo excessivo da API da Groq,
foram implementados os seguintes limites:

| Controle | Limite |
|---|---|
| Tentativas por sessão | 10 por hora |
| Intervalo entre consultas | 5 segundos |
| Cota global | 100 tentativas por dia UTC |
| Expiração por inatividade | 15 minutos |

O controle utiliza uma estrutura SQLite temporária
compartilhada pelos subprocessos.

Reiniciar o servidor reinicia as cotas.
Novas sessões podem contornar a cota individual,
mas não a cota global enquanto o servidor estiver ativo.

Esses mecanismos não constituem uma proteção
distribuída ou persistente.

Também é recomendável configurar limites diretamente
no provedor da API, quando disponíveis.

### Credenciais

As credenciais da API devem ser configuradas
exclusivamente no ambiente do servidor.

Nenhuma chave privada deve ser disponibilizada
no código JavaScript ou no repositório público.

## Limitações

O SentinelaOnline foi desenvolvido como uma
demonstração acadêmica, não como um sistema
de segurança destinado à produção.

- A interface utiliza formulários e saída textual,
  não um painel CRUD inteiramente gráfico.
- Os registros são temporários e não persistentes.
- A identificação de máquina corresponde ao ambiente
  do servidor, não necessariamente ao dispositivo
  físico do visitante.
- Os horários utilizados correspondem ao servidor.
- A autenticação original não foi projetada para
  ambientes de produção.
- A hospedagem gratuita possui recursos limitados.
- As proteções implementadas não substituem uma
  auditoria completa de segurança.

GitHub Pages e serviços de hospedagem exclusivamente
estática não executam o backend Python deste projeto.

O servidor de desenvolvimento do Flask deve ser
utilizado apenas para testes locais.

## Aprendizados

O desenvolvimento do SentinelaOnline proporcionou
uma experiência prática envolvendo:

- Integração entre frontend e backend.
- Desenvolvimento de aplicações web com Python.
- Comunicação entre processos.
- Requisições HTTP.
- Gerenciamento de sessões.
- Integração com APIs de inteligência artificial.
- Segurança e proteção de credenciais.
- Controle de utilização de recursos.
- Design de interfaces e experiência do usuário.
- Hospedagem e deploy de aplicações.
- Versionamento de código.

O projeto representa uma oportunidade de conectar
os conhecimentos adquiridos durante a formação
acadêmica com aplicações práticas da computação.

## Projeto original

O SentinelaLog foi desenvolvido na disciplina
de Fundamentos de Programação da CESAR School.

**Equipe original:**

- André Allysson
- Bernardo Goudel
- Mateus Luiz
- Pedro Ataide
- Steven Lin

**Orientação e agradecimentos:**

- Victor Costa
- Carol Melo

Repositório original:

https://github.com/yuk1407/Projeto-de-FP

A versão web foi desenvolvida posteriormente por
Pedro Ataide, como uma iniciativa de aprendizado
e continuidade do projeto acadêmico.

## Autor da adaptação web

**Pedro Ataide**

Estudante de Ciência da Computação — CESAR School.

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/pmac0S)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pedro-ataide-costa/)
[![Portfolio](https://img.shields.io/badge/Portfólio-000000?style=for-the-badge&logo=googlechrome&logoColor=white)](https://pmac0s.github.io/)

---

<div align="center">

<img src="static/favicon.svg" width="30" alt="SentinelaOnline">

**SentinelaOnline — Do terminal à web.**

Desenvolvido com curiosidade e vontade de aprender.

CESAR School · 2026

</div>
