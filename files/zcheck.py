#!/usr/bin/env python3
"""zcheck.py - linter e transpiler Z -> C per il sottoinsieme di Z usato nei benchmark.

Accetta SOLO i costrutti che compaiono nei file .z gia' presenti nella suite
(ackermann, alias, alloc_churn, hash, mandelbrot, string_concat). Qualunque
altra cosa (<=, !=, &&, else, while, array, commenti, ...) viene segnalata,
cosi' i nuovi file non dipendono da feature del compilatore non verificate.

Uso:
    zcheck.py file.z                 # solo lint
    zcheck.py file.z --emit-c out.c  # lint + C equivalente (per confrontare l'output)
"""
from __future__ import annotations

import re
import sys

TYPES = {"int32", "int64", "uint64", "flt64", "str", "ptr", "void"}
C_TYPES = {"int32": "int32_t", "int64": "int64_t", "uint64": "uint64_t",
           "flt64": "double", "str": "char *", "ptr": "void *", "void": "void"}
KEYWORDS = {"extern", "proc", "if", "for", "break", "ret"} | TYPES
BUILTINS = {"alloc": ("ptr", 1), "free": ("void", 1)}
BINOPS = [["==", "<", ">"], ["+", "-"], ["*", "/", "%"]]

TOKEN_RE = re.compile(r"""
    (?P<ws>\s+)
  | (?P<float>\d+\.\d+)
  | (?P<int>\d+)
  | (?P<str>"(?:\\.|[^"\\])*")
  | (?P<ident>[A-Za-z_][A-Za-z0-9_]*)
  | (?P<sym>\.\.\.|->|==|[|(){};+\-*/%<>&])
""", re.X)


class ZError(Exception):
    pass


def lex(src: str) -> list[tuple[str, str, int]]:
    out, pos, line = [], 0, 1
    while pos < len(src):
        m = TOKEN_RE.match(src, pos)
        if not m:
            raise ZError(f"riga {line}: carattere/operatore non supportato: {src[pos:pos+8]!r}")
        kind = m.lastgroup
        text = m.group()
        if kind != "ws":
            out.append((kind, text, line))
        line += text.count("\n")
        pos = m.end()
    out.append(("eof", "", line))
    return out


class Parser:
    def __init__(self, toks):
        self.t, self.i = toks, 0
        self.procs: dict[str, tuple[str, int]] = dict(BUILTINS)
        self.externs: dict[str, str] = {}
        self.scopes: list[dict[str, str]] = []
        self.cur_ret = "void"
        self.out: list[str] = []

    # --- helpers
    def peek(self, k=0):
        return self.t[self.i + k]

    def err(self, msg):
        raise ZError(f"riga {self.peek()[2]}: {msg} (trovato {self.peek()[1]!r})")

    def eat(self, text=None, kind=None):
        k, v, _ = self.peek()
        if (text is not None and v != text) or (kind is not None and k != kind):
            self.err(f"atteso {text or kind}")
        self.i += 1
        return v

    def at(self, text):
        return self.peek()[1] == text and self.peek()[0] in ("sym", "ident")

    def parse_type(self) -> str:
        v = self.eat(kind="ident")
        if v not in TYPES:
            self.i -= 1
            self.err("tipo sconosciuto")
        stars = ""
        while self.at("*"):
            self.i += 1
            stars += "*"
        return v + stars

    @staticmethod
    def ctype(t: str) -> str:
        base = t.rstrip("*")
        return C_TYPES[base] + "*" * (len(t) - len(base))

    def is_type_start(self):
        return self.peek()[0] == "ident" and self.peek()[1] in TYPES

    def lookup(self, name):
        for s in reversed(self.scopes):
            if name in s:
                return s[name]
        self.err(f"variabile non dichiarata: {name}")

    # --- top level
    def program(self) -> str:
        # prima passata: raccoglie le firme (permette ricorsione/uso prima della definizione)
        save = self.i
        while self.peek()[0] != "eof":
            if self.at("extern"):
                self.i += 1
                name = self.eat(kind="ident")
                self.eat("(")
                n = 0
                if not self.at(")"):
                    while True:
                        if self.at("..."):
                            self.i += 1
                        else:
                            self.parse_type()
                            n += 1
                        if self.at("|"):
                            self.i += 1
                            continue
                        break
                self.eat(")")
                self.eat("->")
                self.externs[name] = self.parse_type()
            elif self.at("proc"):
                self.i += 1
                name = self.eat(kind="ident")
                self.eat("(")
                n = 0
                while not self.at(")"):
                    self.parse_type()
                    self.eat(kind="ident")
                    n += 1
                    if self.at("|"):
                        self.i += 1
                self.eat(")")
                ret = "int32" if name == "main" else "void"
                if self.at("->"):
                    self.i += 1
                    ret = self.parse_type()
                self.procs[name] = (ret, n)
                depth = 0
                while True:
                    v = self.eat()
                    if v == "{":
                        depth += 1
                    elif v == "}":
                        depth -= 1
                        if depth == 0:
                            break
            else:
                self.err("atteso 'extern' o 'proc'")
        if "main" not in self.procs:
            raise ZError("manca proc main")
        self.i = save

        while self.peek()[0] != "eof":
            if self.at("extern"):
                while not self.at("->"):
                    self.i += 1
                self.i += 1
                self.parse_type()
            else:
                self.proc()
        return "\n".join(self.out)

    def proc(self):
        self.eat("proc")
        name = self.eat(kind="ident")
        self.eat("(")
        params, scope = [], {}
        while not self.at(")"):
            t = self.parse_type()
            n = self.eat(kind="ident")
            scope[n] = t
            params.append((t, n))
            if self.at("|"):
                self.i += 1
        self.eat(")")
        ret = "int32" if name == "main" else "void"
        if self.at("->"):
            self.i += 1
            ret = self.parse_type()
        self.cur_ret = ret
        self.scopes = [scope]
        if name == "main":
            sig = "int main(int argc, char **argv)" if params else "int main(void)"
            body_pre = "(void)argv;" if params else ""
            if params and params[0][1] != "argc":
                self.err("il parametro di main deve chiamarsi argc")
        else:
            plist = ", ".join(f"{self.ctype(t)} {n}" for t, n in params) or "void"
            sig = f"static {self.ctype(ret)} {name}({plist})"
            body_pre = ""
        self.out.append(sig)
        self.block(pre=body_pre)
        self.out.append("")

    def block(self, pre=""):
        self.eat("{")
        self.out.append("{" + pre)
        self.scopes.append({})
        while not self.at("}"):
            self.stmt()
        self.eat("}")
        self.scopes.pop()
        self.out.append("}")

    # --- statements
    def stmt(self):
        if self.is_type_start():
            t = self.parse_type()
            n = self.eat(kind="ident")
            self.eat("->")
            e, et = self.expr()
            self.eat(";")
            self.scopes[-1][n] = t
            self.out.append(f"{self.ctype(t)} {n} = {e};")
        elif self.at("if"):
            self.i += 1
            self.eat("(")
            c, _ = self.expr()
            self.eat(")")
            self.out.append(f"if ({c})")
            self.block()
            if self.at("else"):
                self.err("'else' non e' mai usato nei file esistenti: non verificato")
        elif self.at("for"):
            self.i += 1
            self.eat("(")
            t = self.parse_type()
            n = self.eat(kind="ident")
            self.eat("->")
            init, _ = self.expr()
            self.eat("|")
            self.scopes.append({n: t})
            cond, _ = self.expr()
            self.eat("|")
            step, _ = self.expr()
            self.eat(")")
            self.out.append(f"for ({self.ctype(t)} {n} = {init}; {cond}; {n} = {step})")
            self.block()
            self.scopes.pop()
        elif self.at("break"):
            self.i += 1
            self.eat(";")
            self.out.append("break;")
        elif self.at("ret"):
            self.i += 1
            e, _ = self.expr()
            self.eat(";")
            self.out.append(f"return {e};")
        else:
            lhs, _ = self.unary()
            if self.at("->"):
                self.i += 1
                e, _ = self.expr()
                self.eat(";")
                self.out.append(f"{lhs} = {e};")
            else:
                self.eat(";")
                self.out.append(f"{lhs};")

    # --- expressions
    def expr(self, level=0):
        if level == len(BINOPS):
            return self.unary()
        left, lt = self.expr(level + 1)
        while self.peek()[0] == "sym" and self.peek()[1] in BINOPS[level]:
            op = self.eat()
            right, rt = self.expr(level + 1)
            if op == "+" and (lt == "str" or rt == "str"):
                left, lt = f"zconcat({left}, {right})", "str"
            else:
                left = f"({left} {op} {right})"
                lt = "flt64" if "flt64" in (lt, rt) else (lt if lt != "?" else rt)
        return left, lt

    def unary(self):
        if self.at("*"):
            self.i += 1
            e, t = self.unary()
            return f"(*{e})", t.rstrip("*") if t.endswith("*") else "?"
        if self.at("&"):
            self.i += 1
            e, t = self.unary()
            return f"(&{e})", t + "*"
        return self.primary()

    def primary(self):
        k, v, _ = self.peek()
        if k == "int":
            self.i += 1
            return v, "int64"
        if k == "float":
            self.i += 1
            return v, "flt64"
        if k == "str":
            self.i += 1
            return v, "str"
        if self.at("("):
            self.i += 1
            e, t = self.expr()
            self.eat(")")
            return f"({e})", t
        if k == "ident" and v not in KEYWORDS:
            self.i += 1
            if self.at("("):
                self.i += 1
                args = []
                if not self.at(")"):
                    while True:
                        a, _ = self.expr()
                        args.append(a)
                        if self.at("|"):
                            self.i += 1
                            continue
                        break
                self.eat(")")
                if v in self.procs:
                    rt, n = self.procs[v]
                    if len(args) != n:
                        self.err(f"{v}: attesi {n} argomenti, trovati {len(args)}")
                elif v in self.externs:
                    rt = self.externs[v]
                else:
                    self.err(f"funzione non dichiarata: {v}")
                cname = {"alloc": "malloc"}.get(v, v)
                return f"{cname}({', '.join(args)})", rt
            return v, self.lookup(v)
        self.err("espressione non valida")


PRELUDE = """#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char *zconcat(const char *x, const char *y) {
    size_t xl = strlen(x), yl = strlen(y);
    char *r = malloc(xl + yl + 1);
    memcpy(r, x, xl); memcpy(r + xl, y, yl + 1);
    return r;
}
"""


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    try:
        body = Parser(lex(open(path, encoding="utf-8").read())).program()
    except ZError as e:
        print(f"{path}: ERRORE: {e}")
        return 1
    if "--emit-c" in sys.argv:
        with open(sys.argv[sys.argv.index("--emit-c") + 1], "w", encoding="utf-8") as f:
            f.write(PRELUDE + body + "\n")
    print(f"{path}: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
