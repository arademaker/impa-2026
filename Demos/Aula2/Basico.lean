/- Aula 2, vibe coding 1: tipos, termos e funções.
Gabarito; sem dependências, só Lean puro. -/

namespace Aula2

/- Tudo em Lean tem um tipo. `#check` mostra o tipo de um termo. -/
#check 42
#check "IMPA"
#check (3.14 : Float)
#check [1, 2, 3]
#check (1, "um")

/- Funções: o tipo `Nat → Nat` é o tipo das funções de naturais em
naturais. Aplicação é justaposição: `dobro 21`, sem parênteses. -/
def dobro (n : Nat) : Nat := 2 * n

#check dobro
#eval dobro 21

/- Funções de mais de um argumento, uma seta por vez (currying). -/
def soma3 (a b c : Nat) : Nat := a + b + c

#check soma3
#eval soma3 1 2 3

/- Funções anônimas: `fun x => …`. -/
#eval (fun n => n + 1) 41
#eval (List.range 10).map (fun n => n * n)

/- Funções definidas por casos (pattern matching) e recursão. -/
def fib : Nat → Nat
  | 0     => 0
  | 1     => 1
  | n + 2 => fib n + fib (n + 1)

#eval (List.range 10).map fib

/- Os tipos também são termos, e também têm tipo. -/
#check Nat
#check Nat → Nat

end Aula2
