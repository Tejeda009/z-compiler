"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const extRoot = path.join(__dirname, "..");
const {
  shellQuote,
  compilerArgs,
  defaultOutputPath,
  pickCompilerJar,
} = require("../lib/compile");

test("package.json is valid JSON with required contribution points", () => {
  const pkg = JSON.parse(fs.readFileSync(path.join(extRoot, "package.json"), "utf8"));
  assert.equal(pkg.main, "./extension.js");
  assert.ok(pkg.engines.vscode, "vscode engine range declared");
  const langs = pkg.contributes.languages;
  assert.equal(langs.length, 1);
  assert.deepEqual(langs[0].extensions, [".z"]);
  assert.equal(pkg.contributes.grammars[0].scopeName, "source.z");
  const commandIds = pkg.contributes.commands.map((c) => c.command);
  assert.ok(commandIds.includes("z.compileFile"));
  assert.ok(commandIds.includes("z.compileAndRun"));
});

test("grammar is valid JSON and keyword list matches src/Lexer/Lexer.java", () => {
  const grammar = JSON.parse(
    fs.readFileSync(path.join(extRoot, "syntaxes", "z.tmLanguage.json"), "utf8")
  );
  assert.equal(grammar.scopeName, "source.z");

  const lexerSrc = fs.readFileSync(
    path.join(extRoot, "..", "..", "src", "Lexer", "Lexer.java"),
    "utf8"
  );

  // pseudo-tokens that are not language keywords
  const pseudoTokens = new Set(["id", "eof", "unused"]);
  const wordTokens = [];
  for (const match of lexerSrc.matchAll(/^\s*[A-Z_]+\("([a-z][a-z0-9]*)", -?\d+\)/gm)) {
    if (!pseudoTokens.has(match[1])) {
      wordTokens.push(match[1]);
    }
  }
  assert.ok(wordTokens.length > 0, "parsed keyword tokens from the lexer");

  const keywordPattern = grammar.repository.keywords.match;
  const typePattern = grammar.repository.types.match;
  const grammarWords = new Set();
  for (const pattern of [keywordPattern, typePattern]) {
    const inner = pattern.match(/\\b\(([^)]+)\)\\b/);
    assert.ok(inner, "pattern uses an alternation group");
    inner[1].split("|").forEach((w) => grammarWords.add(w));
  }

  for (const token of wordTokens) {
    assert.ok(
      grammarWords.has(token),
      `lexer keyword '${token}' missing from the grammar`
    );
  }
});

test("snippets file is valid JSON and each snippet has required fields", () => {
  const snippets = JSON.parse(
    fs.readFileSync(path.join(extRoot, "snippets", "z.json"), "utf8")
  );
  const names = Object.keys(snippets);
  assert.ok(names.length >= 5, "at least a handful of snippets exist");
  for (const name of names) {
    const snip = snippets[name];
    assert.ok(snip.prefix, `${name} has a prefix`);
    assert.ok(snip.body, `${name} has a body`);
    assert.ok(snip.description, `${name} has a description`);
  }
});

test("language configuration comment markers match the lexer", () => {
  const conf = JSON.parse(
    fs.readFileSync(path.join(extRoot, "language-configuration.json"), "utf8")
  );
  assert.equal(conf.comments.lineComment, "//");
  assert.deepEqual(conf.comments.blockComment, ["/*", "*/"]);
});

test("compilerArgs builds java argument list", () => {
  const args = compilerArgs("target/z-compiler-1.0-all.jar", "/tmp/a.z", "/tmp/a");
  assert.deepEqual(args, ["-jar", "target/z-compiler-1.0-all.jar", "/tmp/a.z", "-o", "/tmp/a"]);
});

test("defaultOutputPath strips the extension next to the source", () => {
  assert.equal(defaultOutputPath("/home/u/proj/hello.z"), "/home/u/proj/hello");
  assert.equal(defaultOutputPath("prog.z"), "prog");
});

test("pickCompilerJar picks the newest fat jar or null", () => {
  assert.equal(
    pickCompilerJar(["z-compiler-1.0-all.jar", "z-compiler-2.0-all.jar", "z-compiler-2.0.jar"]),
    "z-compiler-2.0-all.jar"
  );
  assert.equal(pickCompilerJar(["other.jar", "z-compiler-1.0.jar"]), null);
  assert.equal(pickCompilerJar([]), null);
});

test("shellQuote escapes single quotes", () => {
  assert.equal(shellQuote("/tmp/plain"), "'/tmp/plain'");
  assert.equal(shellQuote("/tmp/it's a file.z"), "'/tmp/it'\\''s a file.z'");
});

test("grammar regexes match real Z source samples", () => {
  const grammar = JSON.parse(
    fs.readFileSync(path.join(extRoot, "syntaxes", "z.tmLanguage.json"), "utf8")
  );
  const numRe = new RegExp(grammar.repository.numbers.match);
  assert.ok(numRe.test("42"));
  assert.ok(numRe.test("3.14"));
  assert.ok(numRe.test("1e3"));

  const opRe = new RegExp(grammar.repository.operators.match);
  assert.ok("->".match(opRe));
  assert.ok("...".match(opRe));
  assert.ok("<=".match(opRe));

  const kwRe = new RegExp(grammar.repository.keywords.match);
  assert.ok("proc".match(kwRe));
  assert.ok("eif".match(kwRe));
  assert.ok(!"procx".match(kwRe) || false, "word boundary keeps procx out");
  assert.equal("procx".match(kwRe), null);

  const typeRe = new RegExp(grammar.repository.types.match);
  assert.ok("int32".match(typeRe));
  assert.equal("int32x".match(typeRe), null);
});
