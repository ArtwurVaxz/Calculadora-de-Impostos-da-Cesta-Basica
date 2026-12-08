# Respostas — Reflexão sobre os paradigmas

**Nome: Arthur Vaz De Oliveira**
**Matrícula: 1901817**

## 1. Orientação a objetos
Quais foram as vantagens e as dificuldades de resolver o problema com classes (semanas 1 e 2)?
A principal vantagem foi a organização do código, já que cada classe ficou responsável por uma parte do sistema, também ajudou na reutilização de código através da herança, evitando repetir métodos para cada tipo de produto. A maior dificuldade foi entender como trabalhar com herança, encapsulamento e a comunicação entre as classes mesmo.

## 2. Programação funcional
Quais foram as vantagens e as dificuldades de resolver o problema com funções puras, sem classes e sem laços (semanas 3 e 4)?
A vantagem foi conseguir dividir o problema em funções menores, deixando cada uma responsável por uma tarefa, também foi legal de utilizar recursos como map, filter e lambda, dos quais sentia uma dificuldade, e aproveitando, a dificuldade foi me adaptar a essa forma de programação, principalmente por não utilizar classes e precisar organizar os cálculos apenas com funções.

## 3. Comparação
Se o governo criasse uma nova categoria de produto (por exemplo, "redução de 30%"), o que você precisaria mudar em cada versão? Qual delas seria mais fácil de alterar? Por quê?
Na programação orientada a objetos, seria necessário criar uma nova classe herdando de Produto e definir a alíquota correspondente. Já na programação funcional, seria necessário adicionar a nova categoria no dicionário de alíquotas e também na calculadora, considero a versão funcional mais fácil de alterar nesse caso, porque basta atualizar as alíquotas em vez de criar uma nova classe.

## 4. Alíquota zero
Explique, com suas palavras, por que um produto da cesta básica ainda executa o método `imposto()` em vez de "pular" o cálculo.
Porque o produto continua fazendo parte do sistema de cálculo de impostos, mesmo tendo alíquota zero. O método imposto() é executado normalmente, mas como a alíquota é zero, o resultado do cálculo também será zero. Dessa forma, todos os produtos seguem a mesma lógica, sem precisar criar condições especiais para a cesta básica.
