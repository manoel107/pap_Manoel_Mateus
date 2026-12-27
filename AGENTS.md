# Site_Pap — orientações para o Codex

## Objetivo e preferências

Este é um site de fitness para uma Prova de Aptidão Profissional (PAP). O autor quer compreender o código e conseguir explicar as decisões ao júri.

- Responde em português de Portugal. Usa explicações simples, exemplos curtos e caminhos concretos. Explica o motivo das alterações relevantes.
- Mantém o projeto simples. O autor escolheu quatro pastas principais depois de experimentar uma estrutura mais complexa. Evita criar camadas, pastas vazias ou dependências sem uma necessidade concreta.
- Usa inglês nos nomes de pastas, ficheiros e identificadores de código. Dentro de `templates/`, usa nomes de ficheiros em português, em minúsculas e sem acentos. Mantém o texto visível do site em português de Portugal, com acentuação e UTF-8.
- Antes de editar, confirma o estado dos ficheiros relevantes e consulta `git status --short`. Preserva o trabalho existente, incluindo ficheiros ainda sem commit. Se o pedido for apenas para explicar ou mostrar uma proposta, não alteres ficheiros.
- Estas notas descrevem o projeto quando foram escritas. Confirma o estado atual no código e segue as instruções mais recentes do autor.

## Estrutura e funcionamento

- `app.py` inicia o Flask e regista o Blueprint de `routes/home.py`. A página inicial é servida pelo Flask. Abrir o HTML diretamente ou pelo Live Server não processa o Jinja2.
- `templates/base.html` contém a estrutura partilhada, a folha de estilos e o HTMX 2.0.11 via jsDelivr. O carregamento do HTMX requer acesso é Internet. Usa `url_for` para gerar caminhos.
- `GET /` renderiza `templates/inicio.html`, que herda de `base.html` pelo bloco `content`. O botão de demonstração envia `POST /clicked`. O Flask devolve `templates/resposta.html` e o HTMX substitui `#response` com `outerHTML`.
- O wireframe anterior foi apenas um teste. O design final ainda está em aberto. As páginas `equipamentos.html`, `consultoria.html`, `nutricao.html`, `saude.html` e `musculacao.html` estão vazias e ainda não têm rotas. A autenticação em `routes/auth.py` também está por implementar.
- `static/css/input.css` é a origem do Tailwind CSS v4. Edita este ficheiro e as classes dos templates. O CLI gera `static/css/output.css` automaticamente. A deteção usa `source(none)` e declara `templates/` e `static/js/` explicitamente. Usa classes completas e ajusta os caminhos se adicionares outras fontes.
- `static/images/` recebe imagens e `static/rive/` recebe animações. Os ficheiros `main.js`, `rive.js` e `animations.js` em `static/js/` estão vazios. Rive está planeado e GSAP é opcional. Nenhuma destas bibliotecas está integrada.
- `database/schema.sql` ainda está vazio. Está previsto usar SQLite com Python e Letos para administração visual. Ainda não há ligação nem modelo de dados implementado. Mantém bases de dados locais, credenciais e ficheiros `.env` fora do Git.

## Desenvolvimento no Windows

Executa os comandos na raiz do projeto, no PowerShell do VS Code. Usa `npm.cmd` porque a política de execução local bloqueia `npm.ps1`. Usa o Python da aplicação diretamente, sem precisar de ativar o ambiente virtual.

Para trabalhar, abre dois terminais. No primeiro inicia o Flask e no segundo o Tailwind em modo de observação.

```powershell
.\.venv\Scripts\python.exe app.py
```

```powershell
npm.cmd run dev
```

Abre http://127.0.0.1:5000/. Verifica se os processos já estão ativos antes de iniciar outros. O Flask está sem recarregamento automático, pelo que alterações ao código Python exigem reiniciar o servidor.

Numa instalação nova, com Python 3.13 e Node.js LTS disponíveis, prepara as dependências uma vez.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm.cmd ci
npm.cmd run build
```

## Verificação

Depois de alterações ao frontend, compila o CSS antes dos testes. Para alterações ao backend, executa também os testes relevantes.

```powershell
npm.cmd run build
.\.venv\Scripts\python.exe -m unittest test_home
```

`test_home.py` verifica a página inicial, classes do CSS compilado e a resposta parcial do botão. Ao substituir a demonstração, adapta os testes ao novo comportamento. Estes testes usam o cliente Flask e não executam JavaScript. Para alterações de interação, verifica também o resultado no navegador quando possível.

Mantém o README e estas instruções coerentes se mudares os comandos ou a estrutura.
