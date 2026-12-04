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
