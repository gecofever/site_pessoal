Site Pessoal (Currículo em Streamlit)
1. Visão Geral
1.1 Objetivo

Desenvolver um site pessoal (currículo online) utilizando Python + Streamlit, com foco em:

Apresentação profissional clara e estratégica
Destaque para habilidades em Engenharia de Dados
Atrair:
Recrutadores
Tech Leads
CEOs
Servir como portfólio técnico + autoridade profissional
1.2 Público-Alvo
Recrutadores de tecnologia
Tech Leads / Data Leads
Gestores e CEOs
Empresas com foco em dados, analytics e AI
1.3 Proposta de Valor

"Transformo dados em decisões estratégicas com eficiência, automação e escalabilidade."

Diferenciais a destacar:

Experiência prática com ETL e automação
Uso real de ferramentas (Python, SQL, Databricks, Streamlit)
Visão de negócio + técnica
Projetos com impacto mensurável (ex: redução de 70% no tempo de análise)
2. Estrutura do Site
2.1 Navegação (Menu Lateral - Sidebar)

O site deve utilizar menu lateral fixo (Streamlit sidebar) com as seguintes seções:

🏠 Home
👨‍💻 Sobre Mim
🧠 Competências
💼 Experiência Profissional
🎓 Formação Acadêmica
🚀 Projetos
📰 Novidades
📜 Certificações
📞 Contato

3. Definição das Páginas

3.1 🏠 Home
Objetivo:

Primeira impressão — impactar e prender atenção em até 5 segundos.

Elementos obrigatórios:
🔥 Banner principal (ALTAMENTE IMPORTANTE)
Estilo: tecnológico / futurista
Tema: Engenharia de Dados
Elementos visuais:
Linhas de dados / pipelines
Gráficos / dashboards
Código ao fundo (SQL/Python)
Cores: azul, roxo, preto (estilo fintech / data platform)
Texto principal:
Nome: Germano Nascimento

Headline:

Engenheiro de Dados | Data Analyst | AI Engineer

Subheadline:

Especialista em pipelines de dados, automação e analytics para tomada de decisão.

Call-to-actions (CTA):
"Ver Projetos"
"Entrar em Contato"
"Baixar CV"
📰 Seção de Novidades (IMPORTANTE)
Local: abaixo do banner
Atualização: 2x por semana
Conteúdo:
Insights sobre dados
Projetos pessoais
Estudos (Databricks, engenharia de dados)
Resultados (benchmarks, ETL, etc.)

Formato sugerido:

Cards com:
Título
Data
Descrição curta
Link "Ver mais"

3.2 👨‍💻 Sobre Mim

Conteúdo baseado no currículo:

Resumo profissional:
+3 anos em dados
Experiência com ETL, dashboards e automação
Destaques:
Redução de 70% no tempo de análise de estoque
Desenvolvimento de pipelines
Foco atual:
Engenharia de Dados em Cloud
Arquitetura Medalhão
Databricks

3.3 🧠 Competências

Organizar por categorias:

🟦 Linguagens
Python
SQL
🟪 Ferramentas
Databricks
Airflow
Docker
Streamlit
Git
🟩 Conceitos
ETL / ELT
Arquitetura Medalhão
Modelagem de Dados
KPIs e Analytics
Visual:
Barras de progresso ou tags
3.4 💼 Experiência Profissional

Estrutura:

Para cada empresa:

Nome da empresa
Cargo
Período
Principais entregas (bullet points)

Destaque especial para:

Alpargatas:
Automação com Python + SQL
Integração com SAP
Dashboards e KPIs

3.5 🎓 Formação Acadêmica
Pós em Engenharia de Dados e IA
Análise de Sistemas
Engenharia Mecânica
MBA
Intercâmbios

3.6 🚀 Projetos

Estrutura dos projetos:
Cada projeto deve conter:
Nome
Problema
Solução
Tecnologias usadas
Resultado (impacto)

Exemplos:

Sistema de controle de estoque (ETL)
Pipeline automatizado
Sistema SGI
Benchmark ETL (Python vs Pandas vs DuckDB vs Spark)
3.7 📰 Novidades (Página dedicada)

Lista completa de conteúdos:

Artigos curtos
Insights técnicos
Prints de dashboards
Resultados de testes
3.8 📜 Certificações
Planejada:
Databricks Data Engineer Associate (Abril/2026)
3.9 📞 Contato
Email (clicável)
LinkedIn
Botão de WhatsApp (opcional)
Formulário simples (Streamlit)

4. Requisitos Técnicos

4.1 Stack
Python 3.12+
Streamlit
Pandas (para dados dinâmicos)
SQLite ou JSON (para notícias)

4.2 Estrutura do Projeto

/app
 ├── main.py
 ├── pages/
 │    ├── home.py
 │    ├── sobre.py
 │    ├── experiencia.py
 │    ├── projetos.py
 │    ├── contato.py
 │
 ├── components/
 │    ├── navbar.py
 │    ├── cards.py
 │
 ├── assets/
 │    ├── images/
 │    ├── banner.png
 │
 ├── data/
 │    ├── noticias.json

 4.3 Boas Práticas
UX/UI
Layout limpo e moderno
Uso consistente de cores
Mobile friendly (dentro do possível no Streamlit)
Tempo de carregamento rápido
Código
Modularização (pages/components)
Separação de dados e lógica
Uso de funções reutilizáveis
Performance
Cache (st.cache_data)
Evitar processamento pesado na renderização

5. Estratégia de Conteúdo
Frequência:
Atualização: 2x por semana
Tipos de conteúdo:
Insights de Engenharia de Dados
Comparações de ferramentas
Mini tutoriais
Resultados de projetos

6. Diferenciais Estratégicos
Foco em engenharia de dados (não só análise)
Prova prática (projetos reais)
Conteúdo recorrente (novidades)
Visual moderno estilo:
Fintech
Big Tech
Data Platforms

7. Métricas de Sucesso
Tempo médio na página
Cliques em projetos
Contatos recebidos
Visualizações recorrentes

8. Próximos Passos
Criar layout base no Streamlit
Desenvolver Home (prioridade máxima)
Criar sistema de notícias (JSON ou DB)
Inserir conteúdo real (currículo)
Refinar design (banner + identidade visual)
Publicar (Streamlit Cloud)

Gostaria que fosse possivel implementar para que a área de novidades do site, fosse atualizada por IA, ou seja, 2 vezes por semana a IA iria buscar noticias na internet e atualizar o site automaticamente, com alguma novidade da área de engenharia de dados.