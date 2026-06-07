# passforge

CLI password generator written in Python.

## Demonstração

```
passforge — Gerador de Senhas

Tamanho da senha: 18
Incluir números? (s/n): s
Incluir símbolos? (s/n): s

Senha gerada: aB3@kZ#9mQx!2wYp&n
```

## Instalação

```bash
git clone https://github.com/falep9/passforge
cd passforge
```

## Uso

```bash
python main.py
```

## Estrutura

```
passforge/
├── main.py
└── passforge/
    ├── __init__.py
    ├── cli.py        # Interface com o usuário
    └── generator.py  # Lógica de geração de senha
```

## Tecnologias

* Python 3
* secrets (stdlib)

## Autor

[falep9](https://github.com/falep9)