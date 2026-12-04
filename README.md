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
