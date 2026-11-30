# Fila Fácil

O Fila Fácil é um projeto acadêmico que simula a fila de atendimento de uma farmácia. Ele ajuda a organizar a ordem das chamadas e permite acompanhar a senha em atendimento pelo painel.

## Funcionalidades

- Emitir senhas comuns (`C001`, `C002`) e preferenciais (`P001`, `P002`).
- Mostrar quantas pessoas estão esperando em cada fila.
- Chamar senhas preferenciais antes das comuns. Dentro de cada fila, vale a ordem de chegada.
- Atualizar o painel e mostrar um aviso de celular simulado na página a cada chamada.

## Como executar

Você precisa ter o Python 3 instalado. O projeto usa a biblioteca padrão do Python.

1. Baixe o repositório e mantenha `fila_facil_web.py` e `index.html` na mesma pasta.
2. Abra o terminal nessa pasta e execute:

   ```powershell
   python fila_facil_web.py
   ```

3. Deixe o terminal aberto e acesse [http://127.0.0.1:8000](http://127.0.0.1:8000) no navegador.

O servidor Python recebe as ações dos botões e entrega a página atualizada. As senhas ficam em memória durante a execução. Ao reiniciar o servidor, as filas são zeradas.

## Estrutura do projeto

| Arquivo | Responsabilidade |
| --- | --- |
| `fila_facil_web.py` | Define as classes, controla as filas e recebe as ações enviadas pela página. |
| `index.html` | Exibe os botões, o painel, as quantidades em espera e o aviso simulado. |

## Padrão de projeto — Observer

Um padrão de projeto é uma forma reutilizável de organizar o código para resolver um problema recorrente. O **Observer** permite que vários objetos se cadastrem para receber avisos quando um evento acontece.

No Fila Fácil, o evento é a chamada de uma senha. O `Painel` e o `AvisoCelular` se cadastram com `registrar_observador()`. Quando `chamar_proxima()` retira uma senha da fila, a `FilaAtendimento` avisa os dois:

```python
for observador in self.__observadores:
    observador.atualizar(senha)
```

Escolhemos o Observer porque uma única chamada precisa atualizar duas partes da tela. Cada observador decide o que fazer com a senha recebida. Um aviso sonoro poderia ser acrescentado como outro observador sem alterar o método `chamar_proxima()`.

## Conceitos de programação orientada a objetos

| Conceito | Aplicação no código |
| --- | --- |
| **Classes e objetos** | `Senha` define o número, o tipo e o método `codigo()`. Toda chamada a `retirar_senha()` cria um novo objeto dessa classe. |
| **Encapsulamento** | `FilaAtendimento` guarda as filas em `__comuns` e `__preferenciais`. O código da página usa métodos como `retirar_senha()` e `chamar_proxima()`, e a classe controla a regra de prioridade. |
| **Polimorfismo** | `Painel` e `AvisoCelular` respondem à mesma chamada, `atualizar(senha)`. O primeiro atualiza o número em atendimento e o segundo gera a mensagem simulada. |

## Demonstração

1. Com as filas vazias, clique em **Comum** para emitir a `C001`.
2. Clique em **Preferencial** para emitir a `P001`.
3. Clique em **Chamar próxima**. A `P001` aparece primeiro, tanto no painel quanto no aviso simulado.
4. Clique novamente em **Chamar próxima**. A `C001` é chamada.
