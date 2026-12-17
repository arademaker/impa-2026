/- Aula 2: Lean como linguagem.
Deck Verso (verso-slides); renderizado por `Main.lean` em `_slides/aula2/`.
Roteiro com relógio: `ROTEIRO-aula2.md`. Alvo: 50 minutos.

Só Lean puro: nenhum bloco deste deck depende da Mathlib, de propósito —
a mensagem da aula é que os naturais e a indução se constroem do zero.

Cada bloco de código reabre, na parte escondida, `namespace Aula2` e um
`@[expose] public section`: sem a exposição, no sistema de módulos do Lean
4.37, o `rfl` de `zero_add` não poderia desdobrar a definição de `add`.

ARMADILHA do verso-slides: se um trecho `!hide` vier DEPOIS de um `#eval` ou
`#check` no mesmo bloco, a saída desse comando some do slide (sem erro).
Por isso o bloco "A soma, por duas equações" abre o escopo e NÃO o fecha
(o escopo continua aberto entre blocos); quem fecha é o bloco seguinte,
"Uma igualdade de graça…". E o `fib` fica fora de namespace. Depois de
mexer num bloco com `#eval`, conferir no deck renderizado que a saída
aparece. -/
module

public import VersoSlides

open VersoSlides

-- Sem o painel de info, uma caixa de código comporta ~85 colunas.
set_option verso.code.warnLineLength 80
set_option verso.slides.panel false
set_option linter.unusedVariables false

#doc (Slides) "Aula 2: Lean como linguagem" =>

# Introdução ao Lean: programas, teoremas e provas com IA

%%%
backgroundGradient := "linear-gradient(135deg, #0891b2 5%, #0073A3 55%, #005a80 100%)"
%%%

Aula 2: Lean como linguagem

Alexandre Rademaker — FGV/EMAp

[Comissão Especial para Matemática e IA](https://www.sbmac.org.br/comissao-especial-para-matematica-e-inteligencia-artificial/) | 2026-2027

:::notes
0:00. Este primeiro slide é trocado pelo slide de título em `Main.lean`.
:::

# Na aula passada — e hoje

Na aula 1: *por que* o Lean importa. Uma prova, três vezes; o kernel que
confere o que qualquer um — pessoa ou IA — produz.

Hoje, abrimos o capô:

1. *Tipos, termos e funções*: o Lean como linguagem de programação.
2. Os *números naturais definidos do zero*, como tipo indutivo.
3. O que é a *igualdade definicional* — e o que só a *indução* alcança.

:::notes
1:00. Recap de uma frase, sem reapresentar o curso.
:::

# O ambiente

- Uma *pasta* com os arquivos do curso, aberta no *VS Code* com a extensão
  *Lean 4*.
- A *Infoview*, à direita: responde ao cursor, mostra tipos, valores e
  estados de prova.
- Tudo o que eu fizer aqui funciona igual no navegador, em
  [live.lean-lang.org](https://live.lean-lang.org) — sem instalar nada.

:::notes
2:00. Mostrar, não explicar: abrir o VS Code, apontar a Infoview, voltar.
O passo a passo de instalação está no repositório do curso.
:::

# Tipos, termos e funções

%%%
backgroundGradient := "linear-gradient(135deg, #0891b2 5%, #0073A3 55%, #005a80 100%)"
%%%

Agora no *VS Code* — `Demos/Aula2/Basico.lean`.

:::notes
4:00. Percorrer o arquivo célula a célula, com a Infoview aberta. Os três
slides seguintes registram no deck o que foi mostrado ao vivo.
:::

# Todo termo tem um tipo

```lean -stretch
#check 42
#check "IMPA"
#check [1, 2, 3]
#check (1, "um")
```

`#check` pergunta o tipo; `#eval` calcula o valor. A saída ao lado de cada
comando foi calculada pelo Lean quando estes slides foram gerados.

:::notes
5:00. A Infoview mostra o mesmo que o slide. Tipos são verificados antes de
rodar: um erro de tipo é apontado no editor, não em execução.
:::

# Funções

```lean -stretch
def dobro (n : Nat) : Nat := 2 * n

#eval dobro 21

def soma3 (a b c : Nat) : Nat := a + b + c

#check soma3
```

- Aplicação é justaposição: `dobro 21`, sem parênteses.
- `soma3 : Nat → Nat → Nat → Nat` — uma seta por vez (*currying*).
- `fun n => n * n`: funções são valores como quaisquer outros (ao vivo:
  `(List.range 10).map (fun n => n * n)`).

:::notes
8:00. Para o matemático: currying é a equivalência natural entre
A × B → C e A → (B → C). Não demorar.
:::

# Definições por casos e recursão

```lean -stretch
def fib : Nat → Nat
  | 0     => 0
  | 1     => 1
  | n + 2 => fib n + fib (n + 1)

#eval (List.range 10).map fib
```

Uma definição por recorrência, como no papel — e ela *roda*.

Os tipos também são termos, e também têm tipo: `#check Nat` responde
`Nat : Type`.

:::notes
12:00. Plantar a semente da aula 3, com a frase: tudo aqui é termo com tipo;
é essa uniformidade que vai permitir que PROVAS também sejam termos. Não
subir aos universos.
:::

# Os naturais, do zero

%%%
backgroundGradient := "linear-gradient(135deg, #0891b2 5%, #0073A3 55%, #005a80 100%)"
%%%

:::notes
16:00. Bloco em slides/quadro antes de voltar ao VS Code.
:::

# Peano, numa definição

Os axiomas de Peano, como todo matemático os conhece:

1. zero é um número natural;
2. o sucessor de um natural é um natural;
3. *nada mais* é um número natural;
4. *indução*: o que vale para zero e passa de cada `n` ao sucessor, vale
   para todos.

Em Lean, os itens 1–3 são UMA definição:

```lean -stretch
/- !hide -/
namespace Aula2
@[expose] public section
/- !end hide -/
inductive N where
  | zero : N
  | succ : N → N
/- !hide -/
end
end Aula2
/- !end hide -/
```

E o item 4 — a indução — vem *de graça*, gerado pelo próprio tipo.

:::notes
17:00. O `Nat` do Lean, o mesmo dos `#eval` de agora há pouco, é definido
exatamente assim na biblioteca: não é um tipo primitivo da máquina.
(`#check @N.rec` mostra o princípio gerado; só mencionar.)
:::

# A soma, ao vivo

Agora no *VS Code* — `Demos/Aula2/NaturaisLive.lean`:

1. O tipo `N`, escrito do zero.
2. A *soma*, definida por duas equações.
3. Uma igualdade que sai *por computação* — e uma que *não* sai.
4. *Indução*.

:::notes
22:00. Slide-âncora da transição para o VS Code. Os quatro slides seguintes
registram o que foi escrito ao vivo.
:::

# A soma, por duas equações

```lean -stretch
/- !hide -/
namespace Aula2
open N
@[expose] public section
/- !end hide -/
def add : N → N → N
  | zero,   m => m
  | succ n, m => succ (add n m)

#eval add (succ zero) (succ (succ zero))
```

Recursão no *primeiro* argumento:

- `add zero m = m`
- `add (succ n) m = succ (add n m)`

É a definição por recorrência de sempre — e ela computa.

:::notes
24:00. Guardar no quadro as duas equações: os dois slides seguintes vivem
delas.
:::

# Uma igualdade de graça…

```lean -stretch
theorem zero_add (n : N) : add zero n = n := rfl
/- !hide -/
end
end Aula2
/- !end hide -/
```

`add zero n = n` é a *primeira equação* da definição: o lado esquerdo
*reduz* ao direito, por computação.

É a *igualdade definicional* — e `rfl` a confere.

:::notes
28:00. `rfl` = "os dois lados são o mesmo termo, depois de calcular".
O kernel faz a conta.
:::

# …e uma que não sai

```lean +error -stretch
/- !hide -/
namespace Aula2
open N
@[expose] public section
/- !end hide -/
example (n : N) : add n zero = n := rfl
/- !hide -/
end
end Aula2
/- !end hide -/
```

`rfl` *falha*: a definição recursa no *primeiro* argumento, e aqui ele é um
`n` arbitrário — nenhuma equação se aplica.

No papel, `0 + n` e `n + 0` parecem iguais "do mesmo jeito". Para a máquina,
uma vale *por computação*; a outra precisa de *prova*.

:::notes
30:00. O momento importante da aula; dar tempo ao erro na tela. A distinção
igualdade definicional × igualdade provável volta no curso inteiro.
:::

# Indução

```lean -stretch
/- !hide -/
namespace Aula2
open N
@[expose] public section
/- !end hide -/
theorem add_zero (n : N) : add n zero = n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [add, ih]
/- !hide -/
end
end Aula2
/- !end hide -/
```

- Caso base: `add zero zero = zero` — sai por computação.
- Passo: a meta é `add (succ n) zero = succ n`; o lado esquerdo reduz a
  `succ (add n zero)`, e a *hipótese de indução* `ih` fecha.

*Definição indutiva e prova por indução são as duas faces da mesma moeda*: a
indução é o princípio que o próprio tipo `N` gerou.

:::notes
34:00. Fazer no VS Code com calma, mostrando o estado da prova em cada
ramo. Este slide é o registro.
:::

# A prova é um programa

```lean -stretch
/- !hide -/
namespace Aula2
open N
@[expose] public section
/- !end hide -/
theorem add_zero' (n : N) : add n zero = n :=
  match n with
  | zero   => rfl
  | succ n => congrArg succ (add_zero' n)
/- !hide -/
end
end Aula2
/- !end hide -/
```

A mesma prova, escrita como *função recursiva*: para cada `n`, ela constrói
uma evidência de `add n zero = n`.

*Uma prova por indução É um programa recursivo.*

:::notes
40:00. Se o relógio apertar, cortar este slide: a frase final reaparece na
aula 3, que começa exatamente daqui.
:::

# O que levamos da aula

1. *Todo termo tem um tipo* — e tipos são termos também.
2. *Definições indutivas geram indução*: Peano virou uma definição.
3. *Igualdade definicional ≠ igualdade provável*: `rfl` confere computação;
   o resto pede prova.

:::notes
44:00.
:::

# Até a próxima aula

%%%
backgroundGradient := "linear-gradient(135deg, #0891b2 5%, #0073A3 55%, #005a80 100%)"
%%%

Hoje escrevi `theorem` várias vezes sem explicar o que é um teorema para o
Lean.

Na aula 3: *proposições são tipos* — e provas são exatamente os *termos*
desses tipos.

*Alexandre Rademaker* — FGV/EMAp

:::notes
48:00. Gancho dito com calma; é a aula de Curry–Howard. Lembrar o playground
e o repositório.
:::
