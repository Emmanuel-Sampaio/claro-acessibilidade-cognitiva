# Portal de demonstração — Clínica Exemplo

Um portal **fictício** de clínica, com 7 páginas, em duas versões que têm a mesma marca e o mesmo visual:

- **`original/`** — com barreiras cognitivas comuns em serviços reais, de propósito;
- **`ajustada/`** — as mesmas tarefas, aplicando o CLARO.

No ar em <https://emmanuel-sampaio.github.io/claro-acessibilidade-cognitiva/demo/>.

## Estrutura

```text
demonstracao/
├── original/
│   ├── paginas/        o conteúdo de cada página (HTML)
│   ├── js/             a lógica de cada página: um arquivo por página
│   └── estilo.css      o visual próprio da versão original
├── ajustada/
│   ├── paginas/
│   ├── js/             comum.js (funções de todas as páginas) + um arquivo por página
│   └── estilo.css
├── compartilhado/      base.css (marca, cores, botões, campos), fontes, marca.svg, capturas de tela
├── modelos/            pedaços repetidos: esqueleto da página, cabeçalhos, rodapés, faixa, ilustração, ícones
├── apresentacao/       a página que apresenta as duas versões (demo/index.html)
└── gerar.py            monta tudo em documentacao/demo/
```

## As 7 páginas

| Página | Arquivo | Tarefa | Lógica (versão original → ajustada) |
|---|---|---|---|
| Início | `index.html` | Achar o que fazer | carrossel, barra e pop-up que mudam sozinhos → nada se mexe |
| Entrar | `entrar.html` | Entrar com senha e código | CAPTCHA, CPF rígido, código que se apaga em 60 s → 2 passos indicados, código de 10 min |
| Marcar consulta | `agendar.html` | Marcar uma consulta | 17 campos e sessão de 3 min → 4 etapas, rascunho guardado, erros que explicam |
| Minhas consultas | `consultas.html` | Cancelar uma consulta | lixeira que apaga na hora → confirmação e desfazer |
| Resultado de exame | `exame.html` | Entender um exame | só exibição (sem script) |
| Pagamento | `pagamento.html` | Pagar | contagem regressiva, boleto que some → total calculado, código que fica |
| Atendimento | `atendimento.html` | Tirar uma dúvida | robô sem saída → passa para uma pessoa após 2 mensagens |

O nome do arquivo é o mesmo em `paginas/` e em `js/`: a lógica de `paginas/entrar.html` está em `js/entrar.js`.

## Como montar

```bash
python3 demonstracao/gerar.py
```

O script lê `paginas/`, encaixa o cabeçalho e o rodapé de `modelos/`, liga os scripts de `js/` e grava o resultado em `documentacao/demo/`, que o site publica. Na publicação, o GitHub Actions roda este mesmo comando.

**Para mudar uma página**, edite o arquivo em `paginas/` ou `js/` e rode o comando de novo. Não edite `documentacao/demo/`: ele é apagado e refeito a cada montagem.

## Para testar o login

- Código do SMS: **482913**, nas duas versões.
- Versão ajustada: qualquer CPF e qualquer senha.
- Versão original: CPF com pontos e traço (`123.456.789-09`), senha com pelo menos 4 caracteres e os caracteres da imagem, com maiúsculas e minúsculas (a primeira imagem é `x7Kp2`).

Nada é enviado a servidor: tudo acontece no navegador.
