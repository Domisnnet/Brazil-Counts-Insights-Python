![Repo Size](https://img.shields.io/github/repo-size/Domisnnet/Brazil-Counts-Insights-Python?style=flat&label=REPO%20SIZE&labelColor=2d333b&color=0969da)
![Stars](https://img.shields.io/github/stars/Domisnnet/Brazil-Counts-Insights-Python?style=flat&label=STARS&labelColor=2d333b&color=0969da)
![Last Commit](https://img.shields.io/github/last-commit/Domisnnet/Brazil-Counts-Insights-Python?style=flat&label=LAST%20COMMIT&labelColor=2d333b&color=2ea44f)
![Version](https://img.shields.io/github/package-json/v/Domisnnet/Brazil-Counts-Insights-Python?style=flat&label=VERSION&labelColor=2d333b&color=0969da&logo=python&logoColor=white)

<h2 id="sobre-o-projeto">1. 🧠 Brazil Counts Insights - Streamlit + Plotly 🔗</h2>

![Status do Deploy](https://img.shields.io/badge/Status-Online-brightgreen?style=flat&logo=render&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black)
![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)
![Imagem Dashboard](src/assets/images/brazil-counts.png)


> Bem-vindo ao Repositório Oficial do **Brazil Counts Insights**! Uma solução de Business Intelligence `Open Source` em `Python` + `Streamlit` + `Plotly` para visualizar a população dos estados brasileiros. O projeto visa resolver a dor de comparar população por estado e por região sem precisar abrir planilha, utilizando dados do `IBGE - Estimativas de 2024.` Ideal para aprender `Streamlit` + `Pandas` + `Plotly` na prática.


---


<h2>📚 Tabela de Conteúdo:</h2>

| 💻 O Projeto | 🛠 Técnico | 🤝 Comunidade |
| :-----------: | :-------: | :------------: |
| [![1. Sobre](https://img.shields.io/badge/1%20-%20Sobre-4CAF50)](#sobre-o-projeto) | [![5. Destaques](https://img.shields.io/badge/5%20-%20Destaques-607D8B)](#destaques-tecnicos) | [![9. Código](https://img.shields.io/badge/9%20-%20Código-795548)](#codigo-fonte) |
| [![2. Techs](https://img.shields.io/badge/2%20-%20Techs-2196F3)](#tecnologias-utilizadas) | [![6. Como Funciona](https://img.shields.io/badge/6%20-%20Como%20Funciona-009688)](#como-funciona) | [![10. Créditos](https://img.shields.io/badge/10%20-%20Créditos-607D8B)](#creditos) |
| [![3. Acessar](https://img.shields.io/badge/3%20-%20Acessar-FF9800)](#como-acessar) | [![7. Contribuir](https://img.shields.io/badge/7%20-%20Contribuir-3F51B5)](#como-contribuir) | [![11. Licença](https://img.shields.io/badge/11%20-%20Licença-E91E63)](#licenca) |
| [![4. Funcionalidades](https://img.shields.io/badge/4%20-%20Funcionalidades-9C27B0)](#funcionalidades) | [![8. FAQ](https://img.shields.io/badge/8%20-%20FAQ-FFC107)](#faq) | [![12. Perfil](https://img.shields.io/badge/12%20-%20Perfil-212121)](#perfil-do-github) |


---

<h2 id="tecnologias-utilizadas">2. ⚙ Tecnologias Utilizadas:</h2>

| Camada | Tecnologias | Descrição |
| :----- | :---------- | :-------- |
| **Linguagem** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Backend do Dashboard, download e preparo dos Dados |
| **Dashboard** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) | Interface do dashboard, filtros e layout |
| **Dados** | ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Leitura do CSV, limpeza e cálculo de KPIs |
| **Gráficos** | ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white) | Barras, gauges por região e mapa de calor |
| **Download** | ![Requests](https://img.shields.io/badge/Requests-2C2D72?style=flat-square&logo=python&logoColor=white) | Download dos dados em CSV e GeoJSON |
| **Hosting** | ![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black) | Deploy da aplicação |


---

<h2 id="como-acessar">3. 🚀 Como Acessar:</h2>

> Clique no botão abaixo para abrir o Brazil Counts Insights Online:

<div align="left">
  <a href="https://brazil-counts-insights-python.onrender.com" target="_blank">
    <img src="src/assets/images/botao.webp" height="70" alt="Botão Acessar" />
  </a>
</div>

---

<h2 id="funcionalidades">4. 🧩 Funcionalidades Principais:</h2>

<h3>As principais Funcionalidades desse Projeto:</h3>

| Funcionalidade | Descrição |
| :------------- | :-------- |
| 📊 **População Total — 211,76 mi** | Visão imediata do tamanho do Brasil em milhões de habitantes |
| 🏆 **Maior Estado — São Paulo (SP) — 46,65 mi** | Identificação do estado com maior população |
| 📉 **Menor Estado — Roraima (RR) — 0,65 mi** | Identificação do estado com menor população |
| 🗺 **Região Mais Populosa — Sudeste — 87,97 mi** | Visibilidade da região que concentra mais gente |
| 🗺 **Mapa de Calor** | Coropleto dos Estados com: `GeoJSON` ,  `br_states.geojson` , hover por Estado |
| 📥 **Download de Dados** | Scripts `download_csv.py` e `download_geojson.py` para baixar os Dados |


---

<h2 id="destaques-tecnicos">5. 💻 Destaques Técnicos:</h2>

<h3> 🧠 Modelo de Dados Separado — `data_model.py`:</h3>

> A lógica não fica dentro do Dashboard. O módulo `data_model.py` concentra `load_data()`, `resumo_por_regiao()` e `kpis()`. O `load_data()` lê `data/raw/estados_ibge.csv`, converte `populacao` para numérico , remove linhas sem população e cria `populacao_mi`. O `kpis()` retorna total , maior , menor , região top , número de estados e de regiões. O Dashboard só renderiza.

<h3> 🔒 Sem Fallback — Nota de Confiabilidade:</h3>

> Este projeto não usa dados embutidos como fallback. Se `data/raw/estados_ibge.csv` não for encontrado , o `load_data()` levanta `FileNotFoundError` e o Dashboard mostra o erro , sem fingir dados. O mesmo vale para o `GeoJSON`: se `data/raw/br_states.geojson` não existir , o mapa avisa que o arquivo não foi encontrado.

<h3> 🚀 Deploy no Render com Streamlit:</h3>

> O deploy usa `Render` com `Python 3` e dependências travadas em `requirements.txt`, e Configuração em `render.yaml`:

```text
streamlit>=1.36.0
pandas>=2.0.0
plotly>=5.20.0
requests>=2.31.0
```

> O `package.json` existe apenas como referência documental para o badge de versão.

---

<h2 id="como-funciona">6. ⚡ Como Funciona por Dentro:</h2>

<h3>Fluxo de uma atualização do dashboard:</h3>

| Passo | O que acontece |
| :----: | :------------- |
| **01** | `Python` baixa os dados com `download_csv.py` / `download_geojson.py` para `data/raw/` |
| **02** | `data_model.load_data()` lê `estados_ibge.csv` e cria `populacao_mi` |
| **03** | `kpis()` e `resumo_por_regiao()` calculam total , maior , menor e região top |
| **04** | `Streamlit` renderiza KPIs , barra Top 10 , gauges por região e coropleto com `Plotly` |
| **05** | Usuário filtra por região e o dashboard recalcula e redesenha tudo |

> Sem planilha. Sem atualização manual. Sem copiar dados. É download + `Pandas` + `Plotly` + `Streamlit`.

<h3>Por que <code>Streamlit</code> + <code>Plotly</code> e não Planilha?</h3>

> O `Streamlit` + `Plotly` dão filtro , hover , zoom e recálculo em tempo real. Com planilha , cada filtro seria manual , sem mapa de calor e sem histórico no `Git.`

---

<h2 id="como-contribuir">7. 🤝 Como Contribuir:</h2>

> Deseja melhorar o design ou adicionar uma nova métrica ❓. Siga o Fluxo Oficial:

| Fase   | Ação     | Link / Comando |
| :----: | :------- | :------------- |
| **01** | **Fork** | [![Fork](https://img.shields.io/badge/-Fazer%20Fork-blue?style=flat-square&logo=github)](https://github.com/Domisnnet/Brazil-Counts-Insights-Python/fork) |
| **02** | **Branch** | `git checkout -b feature/novo-grafico` |
| **03** | **Commit** | `git commit -m 'feat: add gráfico de pizza'` |
| **04** | **Push** | `git push origin feature/novo-grafico` |
| **05** | **PR** | [![Abrir PR](https://img.shields.io/badge/-Abrir%20PR-green?style=flat-square&logo=git)](https://github.com/Domisnnet/Brazil-Counts-Insights-Python/compare) |

<h3>🐛 Encontrou um problema ❓</h3>

> Se algo não estiver funcionando como esperado, não hesite em abrir um Chamado:

[![Issues Abertas](https://img.shields.io/github/issues/Domisnnet/Brazil-Counts-Insights-Python?style=flat-square&color=red&logo=github)](https://github.com/Domisnnet/Brazil-Counts-Insights-Python/issues)
[![Report Bug](https://img.shields.io/badge/Reportar-Erro-critical?style=flat-square&logo=github)](https://github.com/Domisnnet/Brazil-Counts-Insights-Python/issues/new)


---

<h2 id="faq">8. 🧠 Perguntas Frequentes:</h2>

<details>
<summary><strong>Por que a primeira abertura demora? ❓</strong></summary>
<p>
  ⏳<strong>Resposta:</strong> A aplicação está no plano gratuito do Render, que dorme após um período sem uso. A primeira requisição acorda o serviço e pode levar cerca de 50 segundos.
</p>
</details>

<details>
<summary><strong>Os dados são reais ou fictícios? ❓</strong></summary>
<p>
  📊<strong>Resposta:</strong> Os dados utilizados são os do <code>IBGE - Estimativas de 2024</code>, em <code>estados_ibge.csv</code>, para fins de demonstração e estudo de técnicas de BI.
</p>
</details>

<details>
<summary><strong>Por que o dashboard mostra erro de arquivo não encontrado? ❓</strong></summary>
<p>
  ✅<strong>Resposta:</strong> Porque <code>data/raw/estados_ibge.csv</code> não foi encontrado. Rode <code>python download_csv.py</code> e <code>python download_geojson.py</code> para baixar os dados. O projeto não usa dados embutidos como fallback, ele mostra o erro de propósito.
</p>
</details>

<details>
<summary><strong>Posso usar este projeto como base? ❓</strong></summary>
<p>
  🤝<strong>Resposta:</strong> Com certeza! O projeto é <code>Open Source</code> sob <code>Licença MIT</code>. Sinta-se livre para clonar, estudar e adaptar. Só não se esqueça de dar os devidos Créditos ao Autor Original do Projeto.
</p>
</details>


---

<h2 id="codigo-fonte">9. 💻 Código Fonte:</h2>

<h3>Conheça a Estrutura e Organização desse Projeto:</h3>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
[![Repositório](https://img.shields.io/badge/Reposit%C3%B3rio-Domisnnet%2FBrazil--Counts--Insights--Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://github.com/Domisnnet/Brazil-Counts-Insights-Python)


---

<h2 id="creditos">10. 📝 Créditos & Reconhecimentos:</h2>

<h3>Créditos aos Envolvidos no Projeto:</h3>

| Atribuição     | Responsável / Recurso | Descrição |
| :------------: | :-------------------- | :-------- |
| **Python Dev** | **DomisDev** | Exploração , limpeza e visualização dos datasets , backend e deploy |
| **Referência** | **IBGE** | Fonte dos dados — Estimativas de 2024 |
| **Engine Gráfica** | **Plotly** | Barras , gauges e mapa de calor |
| **Dashboard** | **Streamlit** | Interface , filtros e layout |
| **Apoio Técnico** | **Google Gemini** | Padronização e refinamento documental |


---

<h2 id="licenca">11. 📄 Licença:</h2>

Este Projeto está Licenciado sob a:  &nbsp;![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square) &nbsp; e também é: `Open Source.`


---

<h2 id="perfil-do-github">12. 👨💻 Perfil do GitHub:</h2>

<h4>Para conhecer os meus Projetos acesse o <code>Perfil Oficial</code> no <code>GitHub:</code></h4>

<a href="https://github.com/Domisnnet">
  <img src="src/assets/images/DomisDev.png" width="90" alt="Acessar perfil GitHub">
</a>

<p align="center">
  <a href="#sobre-o-projeto">
    <img src=
      "https://img.shields.io/badge/⬆️%20VOLTAR%20AO%20TOPO-26FF00?style=flat&labelColor=111827&color=0A0F1C" alt="Voltar ao topo" style="height: 30px;"
    >
  </a>
</p>
