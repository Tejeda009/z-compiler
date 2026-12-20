# Allocator C: funzionamento e miglioramenti possibili

> File di riferimento: `runtime/allocator.c`
> Questo allocator **è collegato** alla pipeline del compilatore (build Maven, link, declare IR).

---

## 1. Obiettivo dell'allocator

L'allocator C fornisce due funzioni:

- `void *zalloc(size_t size)`
- `void zfree(void *p)`

È pensato per sostituire l'allocator LLVM IR attuale (`@zalloc`/`@zfree`
in `IRBuilder.ensureAllocator`) con una versione compilata da `clang`,
più facile da ottimizzare e da estendere.

Caratteristiche:

- size-class free list (O(1) alloc/free per taglie piccole);
- arena thread-local con bump allocation;
- fallback `malloc` per taglie grandi o arena piena;
- header di 16 byte (`{ size_t size; Header *next; }`).

---

## 2. Struttura dati

```c
typedef struct Header {
    size_t size;          // dimensione utente arrotondata
    struct Header *next;  // collegamento nella free list
} Header;
```

Stato thread-local:

- `free_lists[N_CLASSES]`: una free list per classe di taglia;
- `arena_base`: base dell'arena thread-local;
- `arena_used`: cursore di bump;
- `arena_cap`: capacità arena (1 MiB).

Classi di taglia: 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096,
più una classe "large" per tutto il resto.

---

## 3. Flusso di `zalloc(size)`

1. Se `size == 0`, usa 1.
2. Arrotonda `size` a multiplo di 16.
3. Se `size > 1 MiB`:
   - `malloc(size + HEADER_SIZE)`;
   - inizializza header;
   - ritorna `header + 1`.
4. Calcola `idx = class_index(size)` e `cs = class_size(idx)`.
5. Se `free_lists[idx]` non è vuota:
   - pop del primo blocco;
   - aggiorna `header->size = cs`;
   - ritorna il puntatore utente.
6. Se l'arena non è inizializzata:
   - `aligned_alloc(64, arena_cap)`.
7. Se `arena_used + cs + HEADER_SIZE > arena_cap`:
   - fallback `malloc(cs + HEADER_SIZE)`.
8. Altrimenti bump:
   - `header = arena_base + arena_used`;
   - `arena_used += cs + HEADER_SIZE`;
   - `header->size = cs`;
   - ritorna `header + 1`.

---

## 4. Flusso di `zfree(p)`

1. Se `p == NULL`, ritorna.
2. `header = (Header *)p - 1`.
3. Se `header->size > 1 MiB`:
   - `free(header)` (blocco large).
4. Altrimenti:
   - `idx = class_index(header->size)`;
   - push del blocco sulla free list della classe.

---

## 5. Perché non è nella pipeline

L'allocator C non è ancora collegato perché manca:

- compilazione automatica di `runtime/allocator.c` durante la build Maven;
- estrazione/link del file oggetto/bitcode nel jar;
- modifica di `Main.createProcessBuilder` per passare l'oggetto a `clang`;
- dichiarazione `extern`/`declare` coerenti in `IRBuilder` (oggi `@zalloc`/`@zfree`
  sono generati come IR inline).

Fino a quando non è integrato, il compiler usa l'allocator LLVM IR in
`IRBuilder.ensureAllocator`.

---

## 6. Come integrarlo (senza riscriverlo)

### 6.1 Build

Aggiungere un passo Maven (es. `exec-maven-plugin`) che compila:

```sh
clang -c -O3 -flto -march=native -fno-exceptions \
  runtime/allocator.c -o target/z_runtime.o
```

Includere `target/z_runtime.o` come risorsa del jar.

### 6.2 Link

In `Main.createProcessBuilder`, aggiungere il path dell'oggetto estratto
dal classpath prima di `-o`:

```java
command.add(runtimeObjectPath);
```

### 6.3 Dichiarazioni IR

In `IRBuilder`, sostituire `ensureAllocator()` con:

```java
globals.append("declare noalias ptr @zalloc(i64) allocsize(0) nounwind nosync willreturn\\n");
globals.append("declare void @zfree(ptr) nounwind nosync willreturn\\n");
```

---

## 7. Come migliorarlo senza riscriverlo da zero

### 7.1 Taglie e classi

- Aumentare `N_CLASSES` per coprire taglie fino a 16 KiB o 64 KiB.
- Usare classi non potenze di due (es. 24, 40, 56) per ridurre spreco
  su struct comuni.
- Misurare la distribuzione delle allocazioni reali e adattare le classi.

### 7.2 Arena

- Rendere l'arena growable: se piena, allocare un nuovo chunk e collegarlo
  in una lista di arene.
- Usare `mmap` invece di `aligned_alloc` per arene grandi.
- Aggiungere reset per epoch (`zreset_arena`) per regioni a vita breve.

### 7.3 Large allocations

- Usare `mmap`/`munmap` per blocchi > 64 KiB.
- Allineare a page boundary per grandi allocazioni.

### 7.4 Free list

- Aggiungere coalescing per blocchi adiacenti.
- Mantenere free list ordinate per indirizzo per migliorare località.
- Usare bitmap per size class piccole.

### 7.5 Thread safety

- Stato attuale è `_Thread_local`: veloce ma non condiviso.
- Per uso multi-thread, aggiungere per-thread cache con fallback a un
  allocator globale lock-free.
- Valutare `tcmalloc`/`mimalloc` come backend alternativo.

### 7.6 Debug e profiling

- Aggiungere contatori (alloc count, free count, peak usage).
- Aggiungere red-zone / canary in debug build.
- Esportare statistiche tramite variabili globali leggibili dal programma.

### 7.7 API

- Aggiungere `zrealloc` e `zcalloc`.
- Aggiungere allocazioni allineate (`zalloc_aligned(size, align)`).
- Aggiungere `zreset()` per liberare tutta l'arena in un colpo.

---

## 8. Benchmark consigliati per validarlo

- `alloc_churn`: alloca/free per iterazione.
- `string_concat` / `concat_chain`: allocazioni di stringhe.
- Test di stress: milioni di alloc/free di taglie miste.
- Confronto con `malloc`/`free` su `perf stat` (cache misses, branch misses).

---

## 9. Note finali

- L'allocator C è il candidato con il maggiore impatto singolo sui casi
  allocation/strings, ma è escluso dal piano principale su richiesta.
- `concat_chain` segfaulta con l'allocator IR attuale: va corretto prima di
  includerlo nell'headline.
- Tutte le modifiche all'allocator vanno validate con output identico e
  nessuna regressione > 5%.
