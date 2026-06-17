# Keep Screen Awake

Script simples em Python para manter a tela do Windows ativa até um horário limite configurado.

Ao atingir o horário definido, o script restaura a configuração padrão de energia e bloqueia automaticamente a estação de trabalho.

## Objetivo

Este projeto foi criado para evitar que o computador desligue a tela, entre em suspensão ou fique inativo durante execuções longas.

Ele pode ser usado em cenários como:

* Rotinas RPA
* Automações desktop
* Processamentos demorados
* Execuções noturnas
* Tarefas que não podem ser interrompidas por inatividade

Por padrão, o script mantém a tela ativa até **05:00**.

Após esse horário, ele bloqueia o Windows automaticamente.

## Funcionalidades

* Mantém a tela ativa.
* Evita suspensão automática do Windows.
* Trabalha com horário limite configurável.
* Bloqueia a estação automaticamente ao atingir o horário definido.
* Restaura a configuração padrão de energia ao finalizar.
* Permite encerramento manual com `CTRL + C`.
* Não depende de bibliotecas externas.

## Requisitos

* Windows
* Python 3.10 ou superior

O script utiliza apenas bibliotecas nativas do Python e chamadas internas do Windows por meio do `ctypes`.

## Estrutura do Projeto

```text
keep-screen-awake/
├── main.py
└── README.md
```

## Como Executar

Abra o terminal na pasta do projeto e execute:

```bash
python main.py
```

Ao iniciar, o script exibirá até qual data e horário a tela será mantida ativa:

```text
Mantendo a tela ativa até DD/MM/YYYY 05:00.
Quando chegar no horário limite, o script vai parar e bloquear a tela.
Pressione CTRL + C para parar antes.
```

## Como Alterar o Horário Limite

No arquivo `main.py`, altere a constante abaixo:

```python
HORARIO_LIMITE = datetime_time(5, 0)
```

Exemplo para encerrar às 20:00:

```python
HORARIO_LIMITE = datetime_time(20, 0)
```

## Como Alterar o Intervalo de Verificação

O script verifica periodicamente se o horário limite já foi atingido.

Para alterar esse intervalo, modifique a constante abaixo:

```python
INTERVALO_VERIFICACAO_SEGUNDOS = 30
```

Exemplo para verificar a cada 10 segundos:

```python
INTERVALO_VERIFICACAO_SEGUNDOS = 10
```


## Observações

Este projeto funciona apenas no Windows, pois utiliza funções específicas do sistema operacional:

* `SetThreadExecutionState`
* `LockWorkStation`

Em Linux ou macOS, o script não funcionará sem adaptações.

## Licença

Este projeto pode ser utilizado e adaptado livremente conforme necessidade.
