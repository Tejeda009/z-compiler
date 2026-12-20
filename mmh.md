# Piano massimo performance binario finale

> Documento di lavoro. **Non modifica il progetto**: è una roadmap da implementare.
> Allocator C ora integrato nella pipeline (build Maven + link + declare IR).
> Target: geometric mean `Z vs C` >= `1.20x`, nessun caso in regressione > 5%,
> output identico, zero segfault.

---

## 0. Stato attuale verificato

- **Baseline quick** (17 casi, escluso `concat_chain`): geometric mean ≈ **1.201x**.
- **concat_chain**: da validare con il nuovo allocator integrato.
- **Allocator C**: integrato (compilazione `runtime/allocator.c`, estrazione dal classpath,
  link in `Main.createProcessBuilder`, declare in `IRBuilder`).
- **Non ancora implementato** (gap principali):
  - SSA per variabili non address-taken;
  - idiom recognition (pattern memset/memcpy);
  - PGO a livello `opt` (solo clang attualmente);
  - constant folding/unrolling lato frontend (escluso per richiesta).

---
---

## 1. Come misurare

```sh
python3 benchmarks/bench.py --runs 10 --warmup 2
python3 benchmarks/bench.py --quick
python3 benchmarks/bench.py --case concat_chain   # deve smettere di segfaultare
```

Regole:

1. Non modificare i `.c` di riferimento.
2. Output identico validato dal harness.
3. Pinning CPU + governor `performance`.
4. Tracciare geometric mean per commit.

---

## 2. Leve già presenti (da non regredire)

- `mut` noalias + controllo alias a compile time.
- `llvm.memcpy` al posto di `strcpy`/`strcat`.
- fast-math `contract` di default, `fast` su richiesta.
- loop metadata su backedge.
- attributi funzioni/extern.
- linker flags aggressivi.

Ogni nuova leva va verificata su `benchmarks/bench.py --quick`.

---

## 3. Nuove leve proposte (escluso allocator)

### 3.4 Generazione SSA per variabili non address-taken

**File**: `src/AST/DeclaratorExprAST.java`, `ForAST.java`, `FunctionAST.java`.

Oggi tutte le variabili sono `alloca` + load/store. `opt` fa `mem2reg`,
ma fallisce se l'indirizzo escape. Generare direttamente registri SSA per
variabili il cui indirizzo non è mai preso (`&x`, passaggio a funzione) riduce
IR e aiuta l'optimizer.

Implementazione minima:
- tracciare in `SymbolTable` un flag `addressTaken`;
- se false, non emettere `alloca`, ma usare un registro e phi sui rami.

**Impatto atteso**: +2–5% su compute.

### 3.8 Loop idiom recognition

**File**: `src/AST/ForAST.java`, `src/AST/AssignExprAST.java`.

Riconoscere pattern:
- `for (...) { memset(p, v, n); }` → `llvm.memset`;
- accumulo `sum += a[i]` → reduction metadata;
- copia di array → `llvm.memcpy`.

**Impatto atteso**: +3–8% su loop compute.

### 3.9 Constant folding e unrolling lato frontend

**File**: `src/AST/*ExprAST.java` (metodi `constantValue` già presenti in parte).

Estendere `constantValue` per:
- espressioni aritmetiche costanti;
- condizioni costanti in `if`/`for`;
- unrolling di `for` con bound costante piccolo.

**Impatto atteso**: +2–5% su casi con bound costanti.

### 3.12 Allineamento e dereferenceability

**File**: `src/Codegen/IRBuilder.java`, `src/Codegen/TypeLayout.java`.

- Aggiungere `align N` ai parametri puntatore e ai load/store (già parziale).
- Aggiungere `dereferenceable(N)` per puntatori non-null noti.

**Impatto atteso**: +1–2%.

---

## 4. Implementazione file-per-file

| File | Modifica |
|---|---|
| `src/AST/ForAST.java` | idiom recognition |
| `src/AST/DeclaratorExprAST.java` | SSA per non-address-taken |
| `src/Codegen/SymbolTable.java` | flag `addressTaken` |
| `src/Codegen/TypeLayout.java` | align/dereferenceable |
| `runtime/allocator.c` | miglioramenti size-class/arena (opzionale) |

---

## 5. Priorità e milestone

1. **M1 — nsw + tail call + inlining** (1 settimana): geo atteso 1.22–1.24x.
2. **M2 — SSA + TBAA + assume** (1 settimana): 1.24–1.27x.
3. **M3 — Idiom recognition + constant folding** (1 settimana): 1.27–1.30x.
4. **M4 — PGO + flag** (1 settimana): 1.30–1.35x.

**Criterio**: geo >= 1.20x (già raggiunto), obiettivo stretch 1.30x, zero regressioni.

---

## 6. Rischi e test

- `nsw`/fast-math cambiano semantica: documentare e testare output.
- Metadata malformato fa fallire `opt`: validare con `TestGeneratedIrIsAccepted`.
- Tail call richiede contesto: non marcare chiamate non-tail.
- Ogni PR: `mvn verify` + `benchmarks/bench.py --quick`.

---
