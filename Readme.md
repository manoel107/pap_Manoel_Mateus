# Site PAP

Na raiz do projeto, com Python 3.13 e Node.js instalados, prepara o ambiente no PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm.cmd ci
npm.cmd run build
```

Para desenvolver, executa `npm.cmd run dev` num terminal e
`.\.venv\Scripts\python.exe app.py` noutro. Abre http://127.0.0.1:5000/.

O modo de desenvolvimento do Flask está ativo apenas para execução local com `app.py`. Guarda as alterações e atualiza o navegador com F5.

Podes testar as páginas em `/equipamentos`, `/consultoria`, `/nutricao`, `/saude` e `/musculacao`.
O HTMX é carregado pelo jsDelivr e precisa de acesso à Internet.

Edita os templates em `templates/` e o CSS em `static/css/input.css`.
O Tailwind gera `static/css/output.css`.

Depois de compilar, executa os testes com `.\.venv\Scripts\python.exe -m unittest test_home`.
