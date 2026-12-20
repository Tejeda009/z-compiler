"use strict";

const path = require("path");

/**
 * Escape a file path for use in a POSIX shell command line.
 */
function shellQuote(filePath) {
  return "'" + filePath.replace(/'/g, "'\\''") + "'";
}

/**
 * Compute the compiler jar invocation for a repository checkout.
 * Returns the argument list passed to `java`.
 */
function compilerArgs(jarPath, sourcePath, outPath) {
  return ["-jar", jarPath, sourcePath, "-o", outPath];
}

/**
 * Default output path for a compiled Z source file: same directory,
 * same base name, no extension.
 */
function defaultOutputPath(sourcePath) {
  const dir = path.dirname(sourcePath);
  const base = path.basename(sourcePath, path.extname(sourcePath));
  return path.join(dir, base);
}

/**
 * Find the newest compiler jar in a target/ style directory listing.
 * Accepts an array of file names as produced by fs.readdirSync.
 * Returns null when no fat jar exists yet.
 */
function pickCompilerJar(fileNames) {
  const jars = fileNames
    .filter((name) => /^z-compiler-.*-all\.jar$/.test(name))
    .sort();
  if (jars.length === 0) {
    return null;
  }
  return jars[jars.length - 1];
}

module.exports = {
  shellQuote,
  compilerArgs,
  defaultOutputPath,
  pickCompilerJar,
};
